import sys

from .engine import CalculatorError, evaluate, format_result
from .session import Session


def repl() -> None:
    print("Kalkulator. Wpisz wyrażenie, 'pomoc' albo 'koniec'.")
    session = Session()
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if line in ("koniec", "exit", "q"):
            return
        if not line:
            continue
        try:
            print(session.run(line))
        except (CalculatorError, OSError) as error:
            print(f"Błąd: {error}")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args == ["--cli"]:
        repl()
        return 0
    if args:
        try:
            print(format_result(evaluate(" ".join(args))))
            return 0
        except CalculatorError as error:
            print(f"Błąd: {error}", file=sys.stderr)
            return 1
    from .gui import run

    run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
