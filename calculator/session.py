from pathlib import Path

from .engine import assignment, evaluate, format_result, in_bases

HELP = """Wpisz wyrażenie, np. (2 + 3) * 4, albo przypisz zmienną: cena = 25
  historia     ostatnie wyniki
  zmienne      zapisane zmienne
  systemy      ostatni wynik jako hex, bin i oct
  zapisz PLIK  zapisz historię do pliku
  koniec       wyjdź"""


class Session:
    def __init__(self) -> None:
        self.ans = 0
        self.variables: dict[str, float] = {}
        self.history: list[str] = []

    def run(self, line: str) -> str:
        command, _, argument = line.partition(" ")
        if line == "pomoc":
            return HELP
        if line == "historia":
            return "\n".join(self.history) or "Historia jest pusta"
        if line == "zmienne":
            return "\n".join(f"{k} = {format_result(v)}" for k, v in self.variables.items()) or "Brak zmiennych"
        if line == "systemy":
            return in_bases(self.ans)
        if command == "zapisz" and argument.strip():
            path = Path(argument.strip())
            path.write_text("\n".join(self.history) + "\n", encoding="utf-8")
            return f"Zapisano {len(self.history)} działań w {path}"
        return self.calculate(line)

    def calculate(self, line: str) -> str:
        name, expression = assignment(line)
        self.ans = evaluate(expression, self.ans, self.variables)
        if name:
            self.variables[name] = self.ans
        result = format_result(self.ans)
        self.history.append(f"{line.strip()} {'→' if name else '='} {result}")
        return result
