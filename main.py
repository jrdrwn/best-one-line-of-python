"""Write one line of Python to /output/entry.txt.

The entry line is a walrus-recursive list flattener: it defines the
flattener, calls it on a nested list, and prints the flattened result --
define, demo, and a reusable function, in a single line.

Usage:
    python3 main.py            write the entry line to /output/entry.txt
    python3 main.py --verify   check the gate (1-500 chars, one line,
                               valid Python) and exit 0 on PASS.
"""
import ast
import os
import sys

# The entry line, assembled from named parts.
HEAD = "print((f:=lambda L:[v for e in L for v in (f(e) if isinstance(e,list) else [e])])("
CORE = "[1,[2,[3,[4]]],5]"
TAIL = "))"
ENTRY = HEAD + CORE + TAIL


def check(line):
    """Gate: 1-500 chars, exactly one line, valid Python. None if OK."""
    if not line.strip():
        return "FAIL: entry is only whitespace"
    if not 1 <= len(line) <= 500:
        return f"FAIL: length {len(line)} not in 1..500"
    if "\n" in line or "\r" in line:
        return "FAIL: entry is not a single line"
    try:
        ast.parse(line)
    except SyntaxError as exc:
        return f"FAIL: invalid Python: {exc}"
    return None


def main(argv):
    if "--verify" in argv:
        problem = check(ENTRY)
        print("PASS" if problem is None else problem)
        return 0 if problem is None else 1
    problem = check(ENTRY)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
