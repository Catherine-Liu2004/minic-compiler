"""Preflight generated files without importing any language-specific compiler."""
from pathlib import Path


def same_file(left, right):
    if left.resolve() == right.resolve():
        return True
    try:
        return left.samefile(right)
    except FileNotFoundError:
        return False


def validate_outputs(outputs, inputs):
    """Reject the whole write set before mkdir or overwriting any input/output."""
    outputs = [Path(path) for path in outputs]
    inputs = [Path(path) for path in inputs]
    for index, path in enumerate(outputs):
        if path.exists() and not path.is_file():
            raise ValueError(f'路径冲突：输出 {path} 不是普通文件')
        for parent in path.parents:
            if parent.exists() and not parent.is_dir():
                raise ValueError(f'路径冲突：输出目录 {parent} 不是目录')
        resolved = path.resolve()
        for other in [*inputs, *outputs[:index]]:
            other_resolved = other.resolve()
            if (same_file(path, other) or resolved in other_resolved.parents
                    or other_resolved in resolved.parents):
                raise ValueError(f'路径冲突：输出 {path} 与 {other} 不能共存')
