"""Lexical-only entry point, also usable before the parser integration stage."""
import argparse
import json
from pathlib import Path
import sys
from .codegen import lexer_source
from .errors import RuleError
from .lexspec import build_tables
from .paths import validate_outputs


def generate(lex_path, out):
    out = Path(out)
    validate_outputs([out / 'lexer.py', out / 'lexer_tables.json'], [lex_path])
    tables = build_tables(lex_path)
    texts = {'lexer.py': lexer_source(tables),
             'lexer_tables.json': json.dumps(tables, ensure_ascii=False, indent=2) + '\n'}
    out.mkdir(parents=True, exist_ok=True)
    for name, text in texts.items():
        (out / name).write_text(text, encoding='utf-8')
    return tables


def main():
    parser = argparse.ArgumentParser(description='Generate a standalone lexical analyzer')
    parser.add_argument('--lex', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    try:
        generate(args.lex, args.out)
        return 0
    except (RuleError, OSError, UnicodeError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
