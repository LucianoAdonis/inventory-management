from datetime import date, datetime, timedelta
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Annotated, List, Literal, Optional
from pydantic import BaseModel, Field, StringConstraints, field_validator
from mock_data import inventory_items, orders, demand_forecasts, backlog_items, spending_summary, monthly_spending, category_spending, recent_transactions, purchase_orders

app = FastAPI(title="Factory Inventory Management System")

# Quarter mapping for date filtering
QUARTER_MAP = {
    'Q1-2025': ['2025-01', '2025-02', '2025-03'],
    'Q2-2025': ['2025-04', '2025-05', '2025-06'],
    'Q3-2025': ['2025-07', '2025-08', '2025-09'],
    'Q4-2025': ['2025-10', '2025-11', '2025-12']
}

def filter_by_month(items: list, month: Optional[str]) -> list:
    """Filter items by month/quarter based on order_date field"""
    if not month or month == 'all':
        return items

    if month.startswith('Q'):
        # Handle quarters
        if month in QUARTER_MAP:
            months = QUARTER_MAP[month]
            return [item for item in items if any(m in item.get('order_date', '') for m in months)]
    else:
        # Direct month match
        return [item for item in items if month in item.get('order_date', '')]

    return items

def apply_filters(items: list, warehouse: Optional[str] = None, category: Optional[str] = None,
                 status: Optional[str] = None) -> list:
    """Apply common filters to a list of items"""
    filtered = items

    if warehouse and warehouse != 'all':
        filtered = [item for item in filtered if item.get('warehouse') == warehouse]

    if category and category != 'all':
        filtered = [item for item in filtered if item.get('category', '').lower() == category.lower()]

    if status and status != 'all':
        filtered = [item for item in filtered if item.get('status', '').lower() == status.lower()]

    return filtered

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class InventoryItem(BaseModel):
    id: str
    sku: str
    name: str
    category: str
    warehouse: str
    quantity_on_hand: int
    reorder_point: int
    unit_cost: float
    location: str
    last_updated: str

class Order(BaseModel):
    id: str
    order_number: str
    customer: str
    items: List[dict]
    status: str
    order_date: str
    expected_delivery: str
    total_value: float
    actual_delivery: Optional[str] = None
    warehouse: Optional[str] = None
    category: Optional[str] = None

class DemandForecast(BaseModel):
    id: str
    item_sku: str
    item_name: str
    current_demand: int
    forecasted_demand: int
    trend: str
    period: str
    category: str
    unit_cost: float

class BacklogItem(BaseModel):
    id: str
    order_id: str
    item_sku: str
    item_name: str
    quantity_needed: int
    quantity_available: int
    days_delayed: int
    priority: str
    has_purchase_order: Optional[bool] = False

class PurchaseOrder(BaseModel):
    id: str
    backlog_item_id: str
    supplier_name: str
    quantity: int
    unit_cost: float
    expected_delivery_date: str
    status: str
    created_date: str
    notes: Optional[str] = None

class CreatePurchaseOrderRequest(BaseModel):
    backlog_item_id: str
    supplier_name: str = Field(min_length=1)
    quantity: int = Field(gt=0)
    unit_cost: float = Field(ge=0)
    expected_delivery_date: str
    notes: Optional[str] = None

    @field_validator('supplier_name')
    @classmethod
    def supplier_name_not_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError('supplier_name must not be blank')
        return value

    @field_validator('expected_delivery_date')
    @classmethod
    def expected_delivery_date_is_iso(cls, value: str) -> str:
        # Accept a plain date (YYYY-MM-DD) or a full ISO 8601 datetime
        try:
            datetime.fromisoformat(value)
        except ValueError:
            raise ValueError('expected_delivery_date must be an ISO 8601 date (YYYY-MM-DD)')
        return value

class RestockCandidate(BaseModel):
    sku: str
    name: str
    category: str
    current_stock: int
    forecasted_demand: int
    trend: str
    recommended_qty: int
    unit_cost: float
    line_cost: float
    lead_time_days: int

class RestockOrderItemRequest(BaseModel):
    sku: str
    quantity: int = Field(gt=0)

class CreateRestockOrderRequest(BaseModel):
    budget: float = Field(gt=0)
    items: List[RestockOrderItemRequest] = Field(min_length=1)

class RestockOrderItem(BaseModel):
    sku: str
    name: str
    category: str
    quantity: int
    unit_price: float
    line_total: float
    lead_time_days: int

class RestockOrder(BaseModel):
    id: str
    order_number: str
    items: List[RestockOrderItem]
    total_value: float
    budget: float
    status: str
    order_date: str
    lead_time_days: int
    expected_delivery: str

class QuarterlyReport(BaseModel):
    quarter: str
    total_orders: int
    total_revenue: float
    delivered_orders: int
    avg_order_value: float
    fulfillment_rate: float

class MonthlyTrend(BaseModel):
    month: str
    order_count: int
    revenue: float
    delivered_count: int

# Task fields use camelCase (dueDate) because that is the shape the existing
# frontend (TasksModal.vue and the mock tasks in useAuth.js) already reads
class Task(BaseModel):
    id: str
    title: str
    priority: Literal['high', 'medium', 'low']
    dueDate: str
    status: Literal['pending', 'completed']

class CreateTaskRequest(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
    priority: Literal['high', 'medium', 'low'] = 'medium'
    dueDate: date

# Supplier lead times by item category, in days
LEAD_TIME_DAYS = {
    'Actuators': 10,
    'Circuit Boards': 21,
    'Controllers': 18,
    'Power Supplies': 7,
    'Sensors': 14,
}
DEFAULT_LEAD_TIME_DAYS = 14

# Submitted restocking orders live in memory only, separate from the mock orders
# so they don't change existing order, dashboard, or report totals
restock_orders: list = []
restock_order_counter = 0

# User-created tasks also live in memory only and reset when the server restarts.
# Ids are strings ("TASK-1") so they can never collide with the numeric ids of the
# mock tasks the frontend merges in from the signed-in user's profile (App.vue
# decides whether to call the API by looking a task id up in that mock list).
tasks: list = []
task_counter = 0

# Purchase orders are appended to the list loaded from purchase_orders.json, so GET /api/backlog
# sees them; the counter starts past any seeded entries to keep generated ids unique
purchase_order_counter = len(purchase_orders)

def build_restock_candidates() -> list:
    """Rank forecast items by unmet demand (forecast minus stock on hand), largest first"""
    candidates = []
    for forecast in demand_forecasts:
        sku = forecast['item_sku']
        # A SKU can be stocked in several warehouses; items not in inventory count as zero stock
        current_stock = sum(item['quantity_on_hand'] for item in inventory_items if item['sku'] == sku)
        gap = forecast['forecasted_demand'] - current_stock
        if gap <= 0:
            continue
        unit_cost = forecast['unit_cost']
        candidates.append({
            'sku': sku,
            'name': forecast['item_name'],
            'category': forecast['category'],
            'current_stock': current_stock,
            'forecasted_demand': forecast['forecasted_demand'],
            'trend': forecast['trend'],
            'recommended_qty': gap,
            'unit_cost': unit_cost,
            'line_cost': round(gap * unit_cost, 2),
            'lead_time_days': LEAD_TIME_DAYS.get(forecast['category'], DEFAULT_LEAD_TIME_DAYS),
        })
    candidates.sort(key=lambda c: c['recommended_qty'], reverse=True)
    return candidates

# API endpoints
@app.get("/")
def root():
    return {"message": "Factory Inventory Management System API", "version": "1.0.0"}

@app.get("/api/inventory", response_model=List[InventoryItem])
def get_inventory(
    warehouse: Optional[str] = None,
    category: Optional[str] = None
):
    """Get all inventory items with optional filtering"""
    return apply_filters(inventory_items, warehouse, category)

@app.get("/api/inventory/{item_id}", response_model=InventoryItem)
def get_inventory_item(item_id: str):
    """Get a specific inventory item"""
    item = next((item for item in inventory_items if item["id"] == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.get("/api/orders", response_model=List[Order])
def get_orders(
    warehouse: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[str] = None,
    month: Optional[str] = None
):
    """Get all orders with optional filtering"""
    filtered_orders = apply_filters(orders, warehouse, category, status)
    filtered_orders = filter_by_month(filtered_orders, month)
    return filtered_orders

@app.get("/api/orders/{order_id}", response_model=Order)
def get_order(order_id: str):
    """Get a specific order"""
    order = next((order for order in orders if order["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.get("/api/demand", response_model=List[DemandForecast])
def get_demand_forecasts():
    """Get demand forecasts"""
    return demand_forecasts

@app.get("/api/backlog", response_model=List[BacklogItem])
def get_backlog():
    """Get backlog items with purchase order status"""
    # Add has_purchase_order flag to each backlog item
    result = []
    for item in backlog_items:
        item_dict = dict(item)
        # Check if this backlog item has a purchase order
        has_po = any(po["backlog_item_id"] == item["id"] for po in purchase_orders)
        item_dict["has_purchase_order"] = has_po
        result.append(item_dict)
    return result

@app.get("/api/dashboard/summary")
def get_dashboard_summary(
    warehouse: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[str] = None,
    month: Optional[str] = None
):
    """Get summary statistics for dashboard with optional filtering"""
    # Filter inventory
    filtered_inventory = apply_filters(inventory_items, warehouse, category)

    # Filter orders
    filtered_orders = apply_filters(orders, warehouse, category, status)
    filtered_orders = filter_by_month(filtered_orders, month)

    total_inventory_value = sum(item["quantity_on_hand"] * item["unit_cost"] for item in filtered_inventory)
    low_stock_items = len([item for item in filtered_inventory if item["quantity_on_hand"] <= item["reorder_point"]])
    pending_orders = len([order for order in filtered_orders if order["status"] in ["Processing", "Backordered"]])
    total_backlog_items = len(backlog_items)

    return {
        "total_inventory_value": round(total_inventory_value, 2),
        "low_stock_items": low_stock_items,
        "pending_orders": pending_orders,
        "total_backlog_items": total_backlog_items,
        "total_orders_value": sum(order["total_value"] for order in filtered_orders)
    }

@app.get("/api/spending/summary")
def get_spending_summary():
    """Get spending summary statistics"""
    return spending_summary

@app.get("/api/spending/monthly")
def get_monthly_spending():
    """Get monthly spending breakdown"""
    return monthly_spending

@app.get("/api/spending/categories")
def get_category_spending():
    """Get spending by category"""
    return category_spending

@app.get("/api/spending/transactions")
def get_recent_transactions():
    """Get recent transactions"""
    return recent_transactions

def parse_order_date(order_date: Optional[str]) -> Optional[datetime]:
    """Parse an ISO order date ("2025-01-02T10:57:00"); None when missing or malformed"""
    if not order_date:
        return None
    try:
        return datetime.fromisoformat(order_date)
    except ValueError:
        return None

def filter_report_orders(warehouse: Optional[str], category: Optional[str],
                         status: Optional[str], month: Optional[str]) -> list:
    """Apply the global filter bar to orders exactly the way /api/orders does"""
    return filter_by_month(apply_filters(orders, warehouse, category, status), month)

@app.get("/api/reports/quarterly", response_model=List[QuarterlyReport])
def get_quarterly_reports(
    warehouse: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[str] = None,
    month: Optional[str] = None
):
    """Get quarterly performance reports with optional filtering"""
    # Bucket by (year, quarter number) derived from the parsed date, so any year
    # works (the old code only knew 2025) and the tuple keys sort chronologically
    quarters = {}
    for order in filter_report_orders(warehouse, category, status, month):
        parsed = parse_order_date(order.get('order_date'))
        if parsed is None:
            continue  # an order without a usable date can't be placed in a quarter
        key = (parsed.year, (parsed.month - 1) // 3 + 1)
        bucket = quarters.setdefault(key, {'total_orders': 0, 'total_revenue': 0.0, 'delivered_orders': 0})
        bucket['total_orders'] += 1
        bucket['total_revenue'] += order.get('total_value', 0)
        if order.get('status') == 'Delivered':
            bucket['delivered_orders'] += 1

    result = []
    for year, quarter_number in sorted(quarters):
        bucket = quarters[(year, quarter_number)]
        total_orders = bucket['total_orders']
        result.append({
            'quarter': f"Q{quarter_number}-{year}",
            'total_orders': total_orders,
            # Round here so float noise like 7551977.410000001 never reaches the client
            'total_revenue': round(bucket['total_revenue'], 2),
            'delivered_orders': bucket['delivered_orders'],
            'avg_order_value': round(bucket['total_revenue'] / total_orders, 2),
            'fulfillment_rate': round(bucket['delivered_orders'] / total_orders * 100, 1),
        })
    return result

@app.get("/api/reports/monthly-trends", response_model=List[MonthlyTrend])
def get_monthly_trends(
    warehouse: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[str] = None,
    month: Optional[str] = None
):
    """Get month-over-month trends with optional filtering"""
    months = {}
    for order in filter_report_orders(warehouse, category, status, month):
        parsed = parse_order_date(order.get('order_date'))
        if parsed is None:
            continue
        key = f"{parsed.year:04d}-{parsed.month:02d}"
        bucket = months.setdefault(key, {'month': key, 'order_count': 0, 'revenue': 0.0, 'delivered_count': 0})
        bucket['order_count'] += 1
        bucket['revenue'] += order.get('total_value', 0)
        if order.get('status') == 'Delivered':
            bucket['delivered_count'] += 1

    result = sorted(months.values(), key=lambda m: m['month'])
    for bucket in result:
        bucket['revenue'] = round(bucket['revenue'], 2)
    return result

def find_task(task_id: str) -> dict:
    """Look up a user-created task or raise 404"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
    return task

@app.get("/api/tasks", response_model=List[Task])
def get_tasks():
    """Get user-created tasks, newest first (the UI also prepends new tasks)"""
    return list(reversed(tasks))

@app.post("/api/tasks", response_model=Task, status_code=201)
def create_task(request: CreateTaskRequest):
    """Create a task; new tasks always start as pending"""
    global task_counter
    task_counter += 1
    task = {
        'id': f"TASK-{task_counter}",
        'title': request.title,
        'priority': request.priority,
        'dueDate': request.dueDate.isoformat(),
        'status': 'pending',
    }
    tasks.append(task)
    return task

@app.delete("/api/tasks/{task_id}", response_model=Task)
def delete_task(task_id: str):
    """Delete a task and return what was removed"""
    task = find_task(task_id)
    tasks.remove(task)
    return task

@app.patch("/api/tasks/{task_id}", response_model=Task)
def toggle_task(task_id: str):
    """Flip a task between pending and completed (the UI sends no request body)"""
    task = find_task(task_id)
    task['status'] = 'completed' if task['status'] == 'pending' else 'pending'
    return task

@app.get("/api/restocking/candidates", response_model=List[RestockCandidate])
def get_restock_candidates():
    """Get forecast items with unmet demand, ranked by gap (budget selection happens client-side)"""
    return build_restock_candidates()

@app.get("/api/restocking/orders", response_model=List[RestockOrder])
def get_restock_orders():
    """Get submitted restocking orders, newest first"""
    return list(reversed(restock_orders))

@app.post("/api/restocking/orders", response_model=RestockOrder, status_code=201)
def create_restock_order(request: CreateRestockOrderRequest):
    """Submit a restocking order; prices are looked up server-side, never taken from the client"""
    global restock_order_counter

    forecasts_by_sku = {f['item_sku']: f for f in demand_forecasts}
    seen = set()
    items = []
    for line in request.items:
        if line.sku in seen:
            raise HTTPException(status_code=400, detail=f"Duplicate SKU in order: {line.sku}")
        seen.add(line.sku)
        forecast = forecasts_by_sku.get(line.sku)
        if forecast is None:
            raise HTTPException(status_code=400, detail=f"Unknown SKU: {line.sku}")
        unit_price = forecast['unit_cost']
        items.append({
            'sku': line.sku,
            'name': forecast['item_name'],
            'category': forecast['category'],
            'quantity': line.quantity,
            'unit_price': unit_price,
            'line_total': round(line.quantity * unit_price, 2),
            'lead_time_days': LEAD_TIME_DAYS.get(forecast['category'], DEFAULT_LEAD_TIME_DAYS),
        })

    total_value = round(sum(item['line_total'] for item in items), 2)
    if total_value > request.budget:
        raise HTTPException(
            status_code=400,
            detail=f"Order total {total_value:.2f} exceeds budget {request.budget:.2f}"
        )

    # The order ships complete, so it arrives when the slowest item does
    lead_time_days = max(item['lead_time_days'] for item in items)
    order_date = datetime.now().replace(microsecond=0)

    restock_order_counter += 1
    order = {
        'id': f"RST-{restock_order_counter}",
        'order_number': f"RST-{order_date.year}-{restock_order_counter:04d}",
        'items': items,
        'total_value': total_value,
        'budget': request.budget,
        'status': 'Submitted',
        'order_date': order_date.isoformat(),
        'lead_time_days': lead_time_days,
        'expected_delivery': (order_date + timedelta(days=lead_time_days)).isoformat(),
    }
    restock_orders.append(order)
    return order

@app.post("/api/purchase-orders", response_model=PurchaseOrder, status_code=201)
def create_purchase_order(request: CreatePurchaseOrderRequest):
    """Create a purchase order for a backlog item; each backlog item can have at most one"""
    global purchase_order_counter

    if not any(item['id'] == request.backlog_item_id for item in backlog_items):
        raise HTTPException(status_code=404, detail=f"Backlog item {request.backlog_item_id} not found")
    if any(po['backlog_item_id'] == request.backlog_item_id for po in purchase_orders):
        raise HTTPException(
            status_code=409,
            detail=f"Backlog item {request.backlog_item_id} already has a purchase order"
        )

    purchase_order_counter += 1
    purchase_order = {
        'id': f"PO-{purchase_order_counter}",
        'backlog_item_id': request.backlog_item_id,
        'supplier_name': request.supplier_name,
        'quantity': request.quantity,
        'unit_cost': request.unit_cost,
        'expected_delivery_date': request.expected_delivery_date,
        'status': 'Pending',
        'created_date': datetime.now().replace(microsecond=0).isoformat(),
        'notes': request.notes,
    }
    purchase_orders.append(purchase_order)
    return purchase_order

@app.get("/api/purchase-orders/{backlog_item_id}", response_model=PurchaseOrder)
def get_purchase_order_by_backlog_item(backlog_item_id: str):
    """Get the purchase order for a backlog item (keyed by backlog item id, not PO id)"""
    purchase_order = next((po for po in purchase_orders if po['backlog_item_id'] == backlog_item_id), None)
    if purchase_order is None:
        raise HTTPException(status_code=404, detail=f"Purchase order for backlog item {backlog_item_id} not found")
    return purchase_order

if __name__ == "__main__":
    import os
    import uvicorn
    # PORT lets a second checkout (e.g. a git worktree) run alongside the default server
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8001)))
