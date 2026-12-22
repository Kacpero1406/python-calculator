import pytest

from calculator import CalculatorError, evaluate, format_result
from calculator.__main__ import main
from calculator.session import Session


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 2 * 2", "6"),
        ("(2 + 2) * 2", "8"),
        ("0,1 + 0,2", "0.3"),
        ("2^10", "1024"),
        ("-5 + 3", "-2"),
        ("10 ÷ 4", "2.5"),
        ("7 // 2", "3"),
        ("7 % 4", "3"),
        ("200 * 23%", "46"),
        ("50% + 1", "1.5"),
        ("√(81)", "9"),
        ("sin(30)", "0.5"),
        ("fact(5)", "120"),
        ("asin(0,5)", "30"),
        ("max(2; 3,5; 1)", "3.5"),
        ("avg(1; 2; 6)", "3"),
        ("gcd(12; 18)", "6"),
        ("ceil(2,1)", "3"),
    ],
)
def test_results(expression, expected):
    assert format_result(evaluate(expression)) == expected


def test_ans():
    assert evaluate("ans * 2", ans=21) == 42


@pytest.mark.parametrize(
    "expression",
    [
        "1/0",
        "",
        "2 +",
        "abc",
        "sqrt(-1)",
        "(-8)^0,5",
        "fact(-1)",
        "fact(9999)",
        "9^9^9",
        "2^5000",
        "'a'*9",
        "True",
        "sqrt(1; 2)",
        "gcd(1,5; 2)",
        "min()",
        "1" * 301,
    ],
)
def test_errors(expression):
    with pytest.raises(CalculatorError):
        evaluate(expression)


@pytest.mark.parametrize(
    "attack",
    ["__import__('os').system('id')", "(1).__class__", "open('x')", "[1 for _ in 'a']", "lambda: 1", "sqrt(x=1)"],
)
def test_code_is_never_executed(attack):
    with pytest.raises(CalculatorError):
        evaluate(attack)


def test_command_line(capsys):
    assert main(["2+3"]) == 0
    assert capsys.readouterr().out.strip() == "5"
    assert main(["1/0"]) == 1


def test_variables_and_history(tmp_path):
    session = Session()
    assert session.run("cena = 25") == "25"
    assert session.run("cena * 4") == "100"
    assert session.run("ans + 23%") == "100.23"
    assert session.run("zmienne") == "cena = 25"
    assert session.run("historia").splitlines()[0] == "cena = 25 → 25"
    path = tmp_path / "historia.txt"
    session.run(f"zapisz {path}")
    assert len(path.read_text(encoding="utf-8").splitlines()) == 3


@pytest.mark.parametrize("line", ["pi = 3", "sqrt = 1", "2x = 1", "a = b = 1", "import = 1", "a =", "nieznana + 1"])
def test_wrong_assignments(line):
    session = Session()
    with pytest.raises(CalculatorError):
        session.run(line)
    assert session.variables == {} and session.history == []


def test_number_bases():
    session = Session()
    session.run("255")
    assert session.run("systemy") == "hex 0xff  bin 0b11111111  oct 0o377"
    session.run("0,5")
    with pytest.raises(CalculatorError):
        session.run("systemy")
