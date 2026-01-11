from src.calculator import Calculator


def test_initial_state() -> None:
    calc = Calculator()
    assert calc.display_value == "0"


def test_number_input() -> None:
    calc = Calculator()
    calc.input_number("5")
    assert calc.display_value == "5"
    calc.input_number("2")
    assert calc.display_value == "52"


def test_basic_addition() -> None:
    calc = Calculator()
    calc.input_number("1")
    calc.set_operator("+")
    calc.input_number("2")
    calc.calculate()  # "=" ボタン相当、または次の演算子入力時
    assert calc.display_value == "3"


def test_clear() -> None:
    calc = Calculator()
    calc.input_number("5")
    calc.clear()
    assert calc.display_value == "0"


def test_division_by_zero() -> None:
    calc = Calculator()
    calc.input_number("5")
    calc.set_operator("/")
    calc.input_number("0")
    calc.calculate()
    assert calc.display_value == "Error"

    # エラー後の復帰確認
    calc.clear()
    calc.input_number("2")
    assert calc.display_value == "2"


def test_sequential_calculation() -> None:
    # 1 + 2 = 3, then * 3 = 9
    calc = Calculator()
    calc.input_number("1")
    calc.set_operator("+")
    calc.input_number("2")
    calc.set_operator("*")  # ここで 1+2 が計算されるはず
    assert calc.display_value == "3"

    calc.input_number("3")
    calc.calculate()
    assert calc.display_value == "9"


def test_ignore_multiple_operators() -> None:
    # 演算子を連続して押した場合、最後に入力されたものが有効になる（または無視する）仕様
    calc = Calculator()
    calc.input_number("5")
    calc.set_operator("+")
    calc.set_operator("-")  # - に変更される
    calc.input_number("3")
    calc.calculate()
    assert calc.display_value == "2"
