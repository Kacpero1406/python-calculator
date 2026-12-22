# Kalkulator

Kalkulator z oknem, trybem konsolowym i własnym, bezpiecznym silnikiem wyrażeń.

![Tryb konsolowy](docs/screenshot.png)

## Funkcje

- działania z nawiasami, potęgi, reszta z dzielenia i procenty
- zmienne (`cena = 25`), poprzedni wynik jako `ans` i historia z zapisem do pliku
- funkcje: `sqrt`, `ln`, `log`, `fact`, trygonometria w stopniach oraz `min`, `max`, `avg`, `sum`, `gcd` i `lcm`
- wynik w systemie szesnastkowym, dwójkowym i ósemkowym
- polski przecinek dziesiętny, a argumenty funkcji rozdziela średnik

## Uruchomienie

```bash
python -m calculator             # okno
python -m calculator --cli       # konsola
python -m calculator "200*23%"   # 46
```

## Jak to działa

Najprostszy kalkulator w Pythonie używa `eval()`, ale wtedy wpisanie `__import__('os').system(...)` uruchamia dowolne polecenie. Tutaj wyrażenie jest zamieniane na drzewo składni (`ast`), a program wykonuje tylko elementy z białej listy. Ma też limity, dzięki którym `9^9^9` nie zawiesi komputera.

## Ograniczenia

Wyniki z ułamkami są zaokrąglane do 12 cyfr znaczących. Okno wymaga modułu Tkinter, który na Linuksie bywa osobnym pakietem.

## Testy

```bash
pip install pytest
python -m pytest
```

## Technologie

Python 3.11+ bez dodatkowych bibliotek, Tkinter, pytest, Ruff, GitHub Actions.

---

[Więcej moich projektów](https://github.com/Kacpero1406)
