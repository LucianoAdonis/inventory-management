export default {
  // Navigation
  nav: {
    overview: 'Overview',
    inventory: 'Inventory',
    orders: 'Orders',
    finance: 'Finance',
    demandForecast: 'Demand Forecast',
    restocking: 'Restocking',
    backlog: 'Backlog',
    reports: 'Reports',
    companyName: 'Catalyst Components',
    subtitle: 'Inventory Management System',
    openMenu: 'Open navigation menu',
    closeMenu: 'Close navigation menu',
    collapseSidebar: 'Collapse sidebar',
    expandSidebar: 'Expand sidebar',
    sections: {
      operations: 'Operations',
      planning: 'Planning',
      finance: 'Finance'
    }
  },

  // Dashboard
  dashboard: {
    title: 'Overview',
    kpi: {
      title: 'Key Performance Indicators',
      inventoryTurnover: 'Inventory Turnover Rate',
      ordersFulfilled: 'Orders Fulfilled',
      orderFillRate: 'Order Fill Rate',
      revenue: 'Revenue (Orders)',
      revenueYTD: 'Revenue (Orders) YTD',
      revenueMTD: 'Revenue (Orders) MTD',
      avgProcessingTime: 'Avg Processing Time (Days)',
      goal: 'Goal'
    },
    summary: {
      title: 'Summary'
    },
    orderHealth: {
      title: 'Order Health',
      totalOrders: 'Total Orders',
      revenue: 'Revenue',
      avgOrderValue: 'Avg Order Value',
      onTimeRate: 'On-Time Rate',
      avgFulfillmentDays: 'Avg Fulfillment (Days)',
      total: 'Total'
    },
    ordersByMonth: {
      title: 'Orders by Month'
    },
    inventoryValue: {
      title: 'Inventory Value by Category'
    },
    inventoryShortages: {
      title: 'Inventory Shortages',
      noShortages: 'No inventory shortages - all orders can be fulfilled!',
      noData: 'No inventory data for selected filters',
      orderId: 'Order ID',
      sku: 'SKU',
      itemName: 'Item Name',
      quantityNeeded: 'Quantity Needed',
      quantityAvailable: 'Quantity Available',
      shortage: 'Shortage',
      daysDelayed: 'Days Delayed',
      priority: 'Priority',
      unitsShort: 'units short',
      days: 'days'
    },
    topProducts: {
      title: 'Top Products by Revenue',
      sku: 'SKU',
      product: 'Product',
      category: 'Category',
      warehouse: 'Warehouse',
      stockStatus: 'Stock Status',
      revenue: 'Revenue',
      unitsOrdered: 'Units Ordered',
      firstOrder: 'First Order',
      inStock: 'In Stock',
      lowStock: 'Low Stock'
    }
  },

  // Inventory
  inventory: {
    title: 'Inventory',
    description: 'Track and manage all inventory items',
    stockLevels: 'Stock Levels',
    skus: 'SKUs',
    searchPlaceholder: 'Search by item name...',
    clearSearch: 'Clear search',
    totalItems: 'Total Items',
    totalValue: 'Total Value',
    lowStockItems: 'Low Stock Items',
    warehouses: 'Warehouses',
    table: {
      sku: 'SKU',
      itemName: 'Item Name',
      name: 'Name',
      category: 'Category',
      warehouse: 'Warehouse',
      quantity: 'Quantity',
      quantityOnHand: 'Quantity on Hand',
      reorderPoint: 'Reorder Point',
      unitCost: 'Unit Cost',
      unitPrice: 'Unit Price',
      totalValue: 'Total Value',
      location: 'Location',
      status: 'Status',
      lastUpdated: 'Last Updated'
    }
  },

  // Orders
  orders: {
    title: 'Orders',
    description: 'View and manage customer orders',
    allOrders: 'All Orders',
    totalOrders: 'Total Orders',
    totalRevenue: 'Total Revenue',
    avgOrderValue: 'Avg Order Value',
    onTimeDelivery: 'On-Time Delivery',
    itemsCount: '{count} items',
    quantity: 'Qty',
    submittedOrders: 'Submitted Orders',
    noSubmittedOrders: 'No submitted restocking orders yet.',
    table: {
      orderNumber: 'Order Number',
      orderId: 'Order ID',
      orderDate: 'Order Date',
      date: 'Date',
      customer: 'Customer',
      category: 'Category',
      warehouse: 'Warehouse',
      items: 'Items',
      value: 'Value',
      totalValue: 'Total Value',
      status: 'Status',
      leadTime: 'Lead Time',
      expectedDelivery: 'Expected Delivery',
      actualDelivery: 'Actual Delivery'
    }
  },

  // Finance/Spending
  finance: {
    title: 'Finance Dashboard',
    description: 'Track revenue, costs, and financial performance',
    totalRevenue: 'Total Revenue',
    totalCosts: 'Total Costs',
    netProfit: 'Net Profit',
    avgOrderValue: 'Avg Order Value',
    fromOrders: 'From {count} orders',
    costBreakdown: 'Procurement + Operational + Labor + Overhead',
    margin: 'margin',
    perOrderRevenue: 'Per order revenue',
    revenueVsCosts: {
      title: 'Monthly Revenue vs Costs',
      revenue: 'Revenue',
      costs: 'Total Costs'
    },
    monthlyCostFlow: {
      title: 'Monthly Cost Flow',
      procurement: 'Procurement',
      operational: 'Operational',
      labor: 'Labor',
      overhead: 'Overhead'
    },
    categorySpending: {
      title: 'Spending by Category',
      ofTotal: 'of total'
    },
    transactions: {
      title: 'Recent Transactions',
      id: 'ID',
      description: 'Description',
      vendor: 'Vendor',
      date: 'Date',
      amount: 'Amount'
    }
  },

  // Demand Forecast
  demand: {
    title: 'Demand Forecast',
    description: 'Analyze demand trends and forecasts',
    increasingDemand: 'Increasing Demand',
    stableDemand: 'Stable Demand',
    decreasingDemand: 'Decreasing Demand',
    itemsCount: '{count} items',
    more: 'more...',
    demandForecasts: 'Demand Forecasts',
    table: {
      sku: 'SKU',
      itemName: 'Item Name',
      currentDemand: 'Current Demand',
      forecastedDemand: 'Forecasted Demand',
      change: 'Change',
      trend: 'Trend',
      period: 'Period'
    }
  },

  // Restocking
  restocking: {
    title: 'Restocking',
    description: 'Review forecasted shortages and submit a restocking order within budget',
    filtersNote: "Recommendations cover all warehouses and categories; the filters above don't apply here.",
    budget: 'Restocking Budget',
    budgetSliderLabel: 'Restocking budget',
    stats: {
      budget: 'Budget',
      selectedTotal: 'Selected Total',
      remaining: 'Remaining',
      itemsSelected: 'Items Selected'
    },
    overBudgetWarning: 'Selected items exceed the available budget. Remove an item or increase the budget to place this order.',
    candidatesTitle: 'Restock Candidates',
    selectAll: 'Select all candidates',
    summaryLine: '{count} items · {selected} of {budget} budget',
    resetToRecommendation: 'Reset to recommendation',
    table: {
      sku: 'SKU',
      item: 'Item',
      category: 'Category',
      stock: 'Stock',
      forecast: 'Forecast',
      orderQty: 'Order Qty',
      unitCost: 'Unit Cost',
      lineCost: 'Line Cost',
      leadTime: 'Lead Time'
    },
    leadTimeDays: '{count} days',
    recommended: 'Recommended',
    selectItem: 'Select {name}',
    placeOrder: 'Place Order',
    placingOrder: 'Placing order...',
    genericError: 'Failed to place order. Please try again.',
    orderPlaced: 'Order {orderNumber} placed successfully',
    orderTotal: 'Total: {total}',
    expectedDelivery: 'Expected delivery: {date}',
    viewInOrders: 'View in Orders',
    empty: 'No restocking candidates right now - forecasted demand is covered by current stock.'
  },

  // Reports
  reports: {
    title: 'Performance Reports',
    subtitle: 'View quarterly performance metrics and monthly trends',
    quarterlyPerformance: 'Quarterly Performance',
    monthlyRevenueTrend: 'Monthly Revenue Trend',
    monthOverMonthAnalysis: 'Month-over-Month Analysis',
    table: {
      quarter: 'Quarter',
      totalOrders: 'Total Orders',
      totalRevenue: 'Total Revenue',
      avgOrderValue: 'Avg Order Value',
      fulfillmentRate: 'Fulfillment Rate',
      month: 'Month',
      orders: 'Orders',
      revenue: 'Revenue',
      change: 'Change',
      growthRate: 'Growth Rate'
    },
    stats: {
      totalRevenueYTD: 'Total Revenue (YTD)',
      avgMonthlyRevenue: 'Avg Monthly Revenue',
      totalOrdersYTD: 'Total Orders (YTD)',
      bestQuarter: 'Best Performing Quarter'
    },
    notAvailable: 'N/A',
    noData: 'No report data for the selected filters',
    loadError: 'Failed to load reports'
  },

  // Backlog
  backlog: {
    title: 'Backlog Management',
    description: 'Track and resolve inventory shortages',
    highPriority: 'High Priority',
    mediumPriority: 'Medium Priority',
    lowPriority: 'Low Priority',
    totalItems: 'Total Backlog Items',
    itemsTitle: 'Backlog Items',
    noBacklog: 'No backlog items - all orders can be fulfilled!',
    table: {
      orderId: 'Order ID',
      sku: 'SKU',
      itemName: 'Item Name',
      quantityNeeded: 'Quantity Needed',
      quantityAvailable: 'Quantity Available',
      shortage: 'Shortage',
      daysDelayed: 'Days Delayed',
      priority: 'Priority'
    },
    unitsShort: 'units short',
    days: 'days',
    loadError: 'Failed to load backlog'
  },

  // Filters
  filters: {
    timePeriod: 'Time Period',
    location: 'Location',
    category: 'Category',
    orderStatus: 'Order Status',
    all: 'All',
    allMonths: 'All Months'
  },

  // Statuses
  status: {
    delivered: 'Delivered',
    shipped: 'Shipped',
    processing: 'Processing',
    backordered: 'Backordered',
    submitted: 'Submitted',
    inStock: 'In Stock',
    lowStock: 'Low Stock',
    adequate: 'Adequate'
  },

  // Trends
  trends: {
    increasing: 'increasing',
    stable: 'stable',
    decreasing: 'decreasing'
  },

  // Priority
  priority: {
    high: 'High',
    medium: 'Medium',
    low: 'Low'
  },

  // Categories
  categories: {
    circuitBoards: 'Circuit Boards',
    sensors: 'Sensors',
    actuators: 'Actuators',
    controllers: 'Controllers',
    powerSupplies: 'Power Supplies'
  },

  // Spending Categories
  spendingCategories: {
    rawMaterials: 'Raw Materials',
    components: 'Components',
    equipment: 'Equipment',
    consumables: 'Consumables'
  },

  // Warehouses
  warehouses: {
    sanFrancisco: 'San Francisco',
    london: 'London',
    tokyo: 'Tokyo'
  },

  // Months
  months: {
    jan: 'Jan',
    feb: 'Feb',
    mar: 'Mar',
    apr: 'Apr',
    may: 'May',
    jun: 'Jun',
    jul: 'Jul',
    aug: 'Aug',
    sep: 'Sep',
    oct: 'Oct',
    nov: 'Nov',
    dec: 'Dec',
    january: 'January',
    february: 'February',
    march: 'March',
    april: 'April',
    june: 'June',
    july: 'July',
    august: 'August',
    september: 'September',
    october: 'October',
    november: 'November',
    december: 'December'
  },

  // Profile Menu
  profile: {
    profileDetails: 'Profile Details',
    myTasks: 'My Tasks',
    logout: 'Logout'
  },

  // Profile Details Modal
  profileDetails: {
    title: 'Profile Details',
    email: 'Email',
    department: 'Department',
    location: 'Location',
    phone: 'Phone',
    joinDate: 'Join Date',
    employeeId: 'Employee ID',
    close: 'Close'
  },

  // Tasks Modal
  tasks: {
    title: 'My Tasks',
    taskTitle: 'Task Title',
    taskTitlePlaceholder: 'Enter task title...',
    priority: 'Priority',
    dueDate: 'Due Date',
    addTask: 'Add Task',
    noTasks: 'No tasks yet. Add your first task above!'
  },

  // Language
  language: {
    english: 'English',
    japanese: 'Japanese',
    selectLanguage: 'Select Language'
  },

  // Theme toggle
  theme: {
    label: 'Theme',
    light: 'Light',
    dark: 'Dark',
    system: 'System'
  },

  // Common
  common: {
    loading: 'Loading...',
    error: 'Error',
    noData: 'No data available',
    viewDetails: 'View Details',
    close: 'Close',
    save: 'Save',
    cancel: 'Cancel',
    search: 'Search',
    filter: 'Filter',
    export: 'Export',
    exportCsv: 'Export CSV',
    items: 'items'
  },

  // Purchase Order modal (create/view, launched from the Dashboard backlog table)
  purchaseOrder: {
    actions: 'Actions',
    createButton: 'Create PO',
    viewButton: 'View PO',
    createTitle: 'Create Purchase Order',
    viewTitle: 'Purchase Order Details',
    close: 'Close',
    units: 'units',
    itemSummary: {
      itemName: 'Item',
      sku: 'SKU',
      quantityNeeded: 'Quantity Needed',
      quantityAvailable: 'Quantity Available',
      shortage: 'Shortage'
    },
    form: {
      supplierName: 'Supplier Name',
      supplierNamePlaceholder: 'Enter supplier name...',
      quantity: 'Quantity',
      unitCost: 'Unit Cost',
      expectedDeliveryDate: 'Expected Delivery Date',
      notes: 'Notes',
      notesPlaceholder: 'Optional notes...',
      total: 'Total',
      submit: 'Create Purchase Order',
      submitting: 'Creating...',
      cancel: 'Cancel'
    },
    errors: {
      supplierNameRequired: 'Supplier name is required.',
      quantityMin: 'Quantity must be at least 1.',
      unitCostMin: 'Unit cost cannot be negative.',
      expectedDeliveryDateRequired: 'Expected delivery date is required.',
      expectedDeliveryDatePast: 'Expected delivery date cannot be in the past.',
      generic: 'Failed to create purchase order. Please try again.'
    },
    details: {
      status: 'Status',
      supplier: 'Supplier',
      quantity: 'Quantity',
      unitCost: 'Unit Cost',
      totalCost: 'Total Cost',
      expectedDelivery: 'Expected Delivery',
      createdDate: 'Created Date',
      notes: 'Notes',
      noNotes: 'No notes provided.',
      loading: 'Loading purchase order...',
      loadError: 'Failed to load purchase order.'
    },
    status: {
      pending: 'Pending',
      approved: 'Approved',
      shipped: 'Shipped',
      received: 'Received',
      cancelled: 'Cancelled'
    }
  }
}
