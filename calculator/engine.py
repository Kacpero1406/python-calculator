from __future__ import annotations

import ast
import keyword
import math
import operator
import re

MAX_LENGTH = 300
MAX_EXPONENT = 1_000
MAX_FACTORIAL = 500
MAX_BITS = 10_000


class CalculatorError(ValueError):
    pass


def _power(base, exponent):
    if abs(exponent) > MAX_EXPONENT:
        raise CalculatorError(f"Wykładnik może mieć najwyżej {MAX_EXPONENT}")
    if isinstance(base, int) and base.bit_length() * abs(exponent) > MAX_BITS:
        raise CalculatorError("Wynik jest zbyt duży")
    result = base**exponent
    if isinstance(result, complex):
        raise CalculatorError("Wynik nie jest liczbą rzeczywistą")
    return result


def _factorial(n):
    if n != int(n) or n < 0:
        raise CalculatorError("Silnia działa tylko dla liczb całkowitych nieujemnych")
    if n > MAX_FACTORIAL:
        raise CalculatorError(f"Silnia działa do {MAX_FACTORIAL}")
    return math.factorial(int(n))


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: _power,
}
UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _whole(value):
    if value != int(value):
        raise CalculatorError("Ta funkcja działa tylko dla liczb całkowitych")
    return int(value)


ONE, MANY = (1, 1), (1, 20)
FUNCTIONS = {
    "sqrt": math.sqrt,
    "abs": abs,
    "round": round,
    "ln": math.log,
    "log": math.log10,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "asin": lambda x: math.degrees(math.asin(x)),
    "acos": lambda x: math.degrees(math.acos(x)),
    "atan": lambda x: math.degrees(math.atan(x)),
    "floor": math.floor,
    "ceil": math.ceil,
    "fact": _factorial,
    "min": lambda *x: min(x),
    "max": lambda *x: max(x),
    "avg": lambda *x: sum(x) / len(x),
    "sum": lambda *x: sum(x),
    "gcd": lambda *x: math.gcd(*map(_whole, x)),
    "lcm": lambda *x: math.lcm(*map(_whole, x)),
}
LIMITS = {name: MANY for name in ("min", "max", "avg", "sum", "gcd", "lcm")}
NAME = re.compile(r"[a-z_]\w{0,19}", re.IGNORECASE)
CONSTANTS = {"pi": math.pi, "e": math.e}


def _normalize(expression: str) -> str:
    text = expression.strip()
    for old, new in (("×", "*"), ("÷", "/"), ("−", "-"), ("^", "**"), ("√", "sqrt")):
        text = text.replace(old, new)
    text = text.replace(";", ", ")
    text = re.sub(r"(?<=\d),(?=\d)", ".", text)
    return re.sub(r"(\d+(?:\.\d+)?)\s*%(?!\s*[\w(.])", r"(\1/100)", text)


def assignment(text: str) -> tuple[str | None, str]:
    name, separator, expression = text.partition("=")
    name = name.strip()
    if not separator:
        return None, text
    if not NAME.fullmatch(name):
        raise CalculatorError("Nazwa zmiennej to litery, cyfry i _, np. cena = 25")
    if name in CONSTANTS or name in FUNCTIONS or name == "ans" or keyword.iskeyword(name):
        raise CalculatorError(f"Nazwa {name} jest zajęta")
    return name, expression


def evaluate(expression: str, ans: float = 0, variables: dict | None = None):
    if not expression.strip():
        raise CalculatorError("Wpisz wyrażenie")
    if len(expression) > MAX_LENGTH:
        raise CalculatorError("Wyrażenie jest zbyt długie")
    names = {**(variables or {}), **CONSTANTS, "ans": ans}

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.Name) and node.id in names:
            return names[node.id]
        if isinstance(node, ast.Name):
            raise CalculatorError(f"Nie znam nazwy {node.id}")
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](visit(node.left), visit(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
            return UNARY[type(node.op)](visit(node.operand))
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in FUNCTIONS
            and not node.keywords
        ):
            low, high = LIMITS.get(node.func.id, ONE)
            if not low <= len(node.args) <= high:
                raise CalculatorError(f"Zła liczba argumentów funkcji {node.func.id}")
            return FUNCTIONS[node.func.id](*map(visit, node.args))
        raise CalculatorError("Niedozwolony element wyrażenia")

    try:
        result = visit(ast.parse(_normalize(expression), mode="eval").body)
    except CalculatorError:
        raise
    except ZeroDivisionError:
        raise CalculatorError("Nie można dzielić przez zero") from None
    except OverflowError:
        raise CalculatorError("Wynik jest zbyt duży") from None
    except (SyntaxError, RecursionError, MemoryError):
        raise CalculatorError("Błąd w zapisie wyrażenia") from None
    except (ValueError, TypeError):
        raise CalculatorError("Działanie niedozwolone dla tej liczby") from None
    if isinstance(result, float) and not math.isfinite(result):
        raise CalculatorError("Wynik jest zbyt duży")
    return result


def format_result(value) -> str:
    if isinstance(value, float):
        value = float(f"{value:.12g}")
        if value.is_integer() and abs(value) < 1e15:
            value = int(value)
    return str(value)


def in_bases(value) -> str:
    if isinstance(value, float) and not value.is_integer():
        raise CalculatorError("Zamiana działa tylko dla liczb całkowitych")
    number = int(value)
    return f"hex {number:#x}  bin {number:#b}  oct {number:#o}"
