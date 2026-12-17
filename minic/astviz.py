"""Dependency-free text, DOT and offline SVG tree visualization."""
import json


def children(node):
    for field, value in node.items():
        if isinstance(value, dict) and 'type' in value:
            yield field, value
        elif isinstance(value, list):
            for i, child in enumerate(value):
                if isinstance(child, dict) and 'type' in child:
                    yield f'{field}[{i}]', child


def label(node):
    scalars = [str(value) for key, value in node.items()
               if key not in ('type', 'line', 'col') and not key.startswith('_')
               and not isinstance(value, (dict, list))]
    return ' '.join([node['type']] + scalars)


def text_tree(tree):
    lines = [label(tree)]
    pending = [(tree, '', None)]
    while pending:
        node, prefix, entry = pending.pop()
        if entry is not None:
            field, last = entry
            lines.append(prefix + ('└── ' if last else '├── ') + field + ': ' + label(node))
            prefix += '    ' if last else '│   '
        entries = list(children(node))
        pending.extend((child, prefix, (field, i == len(entries) - 1))
                       for i, (field, child) in reversed(list(enumerate(entries))))
    return '\n'.join(lines) + '\n'


def layout(tree):
    """Iterative subtree layout; HTML refines estimates with actual glyph bounds."""
    nodes, edges = [], []
    pending = [(tree, 0, None, None)]
    while pending:
        node, depth, parent, field = pending.pop()
        text = label(node)
        width = max(110, 24 + sum(10 if ord(c) < 128 else 18 for c in text))
        item = dict(id=len(nodes), text=text, width=width, y=30 + depth * 100, children=[])
        nodes.append(item)
        if parent is not None:
            parent['children'].append(item)
            edges.append((parent['id'], item['id'], field))
        pending.extend((child, depth + 1, item, name)
                       for name, child in reversed(list(children(node))))
    for item in reversed(nodes):
        occupied = sum(c['span'] for c in item['children']) + max(0, len(item['children']) - 1) * 24
        item['span'] = max(item['width'], occupied)
    pending = [(nodes[0], 20)]
    while pending:
        item, left = pending.pop()
        item['x'] = left + item['span'] / 2
        occupied = sum(c['span'] for c in item['children']) + max(0, len(item['children']) - 1) * 24
        cursor = left + (item['span'] - occupied) / 2
        for child in item['children']:
            pending.append((child, cursor))
            cursor += child['span'] + 24
    return nodes, edges, nodes[0]['span'] + 40, max(n['y'] for n in nodes) + 80



def dot_tree(tree):
    nodes, edges, _, _ = layout(tree)
    lines = ['digraph AST {', '  node [shape=box];']
    lines.extend(f'  n{n["id"]} [label={json.dumps(n["text"], ensure_ascii=False)}];' for n in nodes)
    lines.extend(f'  n{a} -> n{b} [label={json.dumps(field)}];' for a, b, field in edges)
    return '\n'.join(lines + ['}']) + '\n'

