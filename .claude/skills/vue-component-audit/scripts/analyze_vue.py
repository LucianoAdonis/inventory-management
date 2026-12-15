#!/usr/bin/env python3
"""Measure Vue 3 single-file components for the vue-component-audit skill.

Heuristic, regex-based, stdlib-only: good enough to rank hot spots, not a parser.
Usage: analyze_vue.py <src_dir> [--json]
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

LARGE_FILE = 400
LARGE_TEMPLATE = 150
MANY_REACTIVE = 10


def block(src, tag):
    """Return (content, start_line) of the first <tag ...>...</tag> block."""
    # Templates nest <template> tags, so match the outermost one by its last closing tag
    if tag == 'template':
        start = re.search(r'<template\b[^>]*>', src)
        end = src.rfind('</template>')
        if not start or end == -1:
            return '', 0
        return src[start.end():end], src[:start.end()].count('\n') + 1
    m = re.search(rf'<{tag}\b[^>]*>(.*?)</{tag}>', src, re.S)
    if not m:
        return '', 0
    return m.group(1), src[:m.start(1)].count('\n') + 1


def lines_of(text):
    return len([l for l in text.splitlines() if l.strip()])


def find_lines(text, pattern, offset):
    return [offset + text[:m.start()].count('\n') for m in re.finditer(pattern, text)]


def analyze(path):
    src = path.read_text(encoding='utf-8')
    tpl, tpl_off = block(src, 'template')
    script, script_off = block(src, 'script')
    style, _ = block(src, 'style')

    vfor_tags = list(re.finditer(r'<[^>]*\bv-for="([^"]+)"[^>]*>', tpl, re.S))
    vfor_no_key, vfor_index_key, inline_in_loop = [], [], []
    for m in vfor_tags:
        tag, expr = m.group(0), m.group(1)
        line = tpl_off + tpl[:m.start()].count('\n')
        key = re.search(r':key="([^"]+)"', tag)
        # "(item, index) in list" -> second alias is the index
        alias = re.match(r'\(\s*\w+\s*,\s*(\w+)', expr)
        if not key:
            vfor_no_key.append(line)
        elif alias and key.group(1).strip() == alias.group(1):
            vfor_index_key.append(line)
        if re.search(r'@\w+="[^"]*=>', tag):
            inline_in_loop.append(line)

    functions = set(re.findall(r'(?:const|let)\s+(\w+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>', script))
    functions |= set(re.findall(r'\bfunction\s+(\w+)\s*\(', script))

    reactive = {
        'ref': len(re.findall(r'\b(?:ref|shallowRef)\(', script)),
        'reactive': len(re.findall(r'\breactive\(', script)),
        'computed': len(re.findall(r'\bcomputed\(', script)),
        'watch': len(re.findall(r'\bwatch(?:Effect)?\(', script)),
    }
    children = sorted(set(re.findall(r'<([A-Z][A-Za-z0-9]+)\b', tpl)))

    total = src.count('\n') + 1
    flags = []
    if total > LARGE_FILE:
        flags.append(f'file > {LARGE_FILE} lines')
    if lines_of(tpl) > LARGE_TEMPLATE:
        flags.append(f'template > {LARGE_TEMPLATE} lines')
    if reactive['ref'] + reactive['reactive'] + reactive['computed'] > MANY_REACTIVE:
        flags.append(f'> {MANY_REACTIVE} reactive sources')
    if vfor_no_key:
        flags.append('v-for without :key')
    if vfor_index_key:
        flags.append('v-for keyed by index')

    return {
        'file': str(path),
        'lines': {'total': total, 'template': lines_of(tpl), 'script': lines_of(script), 'style': lines_of(style)},
        'reactive': reactive,
        'deep_watchers': find_lines(script, r'deep\s*:\s*true', script_off),
        'functions': sorted(functions),
        'children': children,
        'vfor_count': len(vfor_tags),
        'vfor_without_key': vfor_no_key,
        'vfor_index_key': vfor_index_key,
        'inline_handlers_in_vfor': inline_in_loop,
        'flags': flags,
    }


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        sys.exit(__doc__)
    root = Path(args[0])
    results = [analyze(p) for p in sorted(root.rglob('*.vue')) if 'node_modules' not in p.parts]

    defined_in = defaultdict(list)
    for r in results:
        for fn in r['functions']:
            defined_in[fn].append(Path(r['file']).name)
    # Lifecycle-style names are expected everywhere; they aren't reuse candidates
    ignore = {'loadData', 'load', 'handleClose', 'close', 'open'}
    duplicates = {fn: files for fn, files in sorted(defined_in.items()) if len(files) > 1 and fn not in ignore}

    if '--json' in sys.argv:
        print(json.dumps({'components': results, 'duplicated_functions': duplicates}, indent=2))
        return

    results.sort(key=lambda r: r['lines']['total'], reverse=True)
    print(f'{"component":32} {"total":>5} {"tmpl":>5} {"scrpt":>5} {"style":>5} {"ref":>4} {"cmp":>4} {"wch":>4} {"vfor":>4}  flags')
    for r in results:
        l, rx = r['lines'], r['reactive']
        print(f'{Path(r["file"]).name:32} {l["total"]:5} {l["template"]:5} {l["script"]:5} {l["style"]:5} '
              f'{rx["ref"]:4} {rx["computed"]:4} {rx["watch"]:4} {r["vfor_count"]:4}  {"; ".join(r["flags"])}')
    print('\nv-for issues:')
    for r in results:
        name = Path(r['file']).name
        for kind in ('vfor_without_key', 'vfor_index_key', 'inline_handlers_in_vfor'):
            if r[kind]:
                print(f'  {name}: {kind} at lines {r[kind]}')
    print('\nFunctions defined in 2+ components (composable/util candidates):')
    for fn, files in duplicates.items():
        print(f'  {fn}: {", ".join(files)}')


if __name__ == '__main__':
    main()
