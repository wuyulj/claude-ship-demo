"""A small calculator supporting the four basic arithmetic operations.

Usage:
    python3 calculator.py 3 + 4      # prints 7
    python3 calculator.py 10 / 4     # prints 2.5
    python3 calculator.py            # starts an interactive prompt
"""

import operator
import sys

# Map the supported operators to their implementations.
_OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def multiply(a, b):
    """Return a * b."""
    return a * b


def divide(a, b):
    """Return a / b.

    Raises:
        ZeroDivisionError: if b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def calculate(a, op, b):
    """Apply the operator `op` to operands `a` and `b`.

    Raises:
        ValueError: if `op` is not one of +, -, *, /.
    """
    try:
        func = _OPERATIONS[op]
    except KeyError:
        raise ValueError("unsupported operator: {!r}".format(op))
    return func(a, b)


def _format(value):
    """Render a float as an integer when it has no fractional part."""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _evaluate_argv(argv):
    if len(argv) != 3:
        raise ValueError("expected 3 arguments: <a> <op> <b>")
    a_token, op, b_token = argv
    try:
        a = float(a_token)
        b = float(b_token)
    except ValueError:
        raise ValueError("operands must be numbers: {!r}, {!r}".format(a_token, b_token))
    return _format(calculate(a, op, b))


def _repl():
    print("Simple calculator. Enter expressions like '3 + 4', or 'quit' to exit.")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if line.lower() in ("quit", "exit", "q"):
            return
        if not line:
            continue
        try:
            print(_evaluate_argv(line.split()))
        except ValueError as exc:
            print("error: {}".format(exc))
        except ZeroDivisionError as exc:
            print("error: {}".format(exc))


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        _repl()
        return 0
    try:
        print(_evaluate_argv(argv))
    except (ValueError, ZeroDivisionError) as exc:
        print("error: {}".format(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
