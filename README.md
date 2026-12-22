# Kalkulator w Pythonie

Kalkulator z oknem, trybem konsolowym i własnym silnikiem wyrażeń. Bez dodatkowych bibliotek.

```bash
python -m calculator             # okno
python -m calculator --cli       # konsola z historią
python -m calculator "200*23%"   # 46
```

## Co potrafi

- działania z nawiasami, potęgi, reszta z dzielenia i procenty
- `sqrt`, `sin`, `cos`, `tan` (w stopniach), `ln`, `log`, `fact`, stałe `pi` i `e`
- polski przecinek dziesiętny i poprzedni wynik pod nazwą `ans`

## Dlaczego nie `eval()`

Najprostszy kalkulator w Pythonie używa `eval()`, ale wtedy wpisanie `__import__('os').system(...)` uruchamia dowolne polecenie. Tutaj wyrażenie jest zamieniane na drzewo składni (`ast`), a program wykonuje tylko elementy z białej listy. Ma też limity, dzięki którym `9^9^9` nie zawiesi komputera.

## Testy

```bash
pip install pytest
python -m pytest
```
