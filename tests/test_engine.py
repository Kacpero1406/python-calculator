import pytest

from calculator import CalculatorError, evaluate, format_result
from calculator.__main__ import main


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
