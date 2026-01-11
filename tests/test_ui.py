from nicegui import ui

from main import CalculatorUI


def test_ui_initialization() -> None:
    """UI クラスが正しく初期化されるかを確認"""
    ui_app = CalculatorUI()
    assert ui_app.calc is not None
    assert ui_app.display_label is None  # build 前は None


def test_ui_build() -> None:
    """UI コンポーネントが構築されるかを確認"""
    ui_app = CalculatorUI()
    with ui.row():
        ui_app.build()

    assert ui_app.display_label is not None
    assert ui_app.display_label.text == "0"
    assert ui_app.history_column is not None


def test_button_clicking_updates_display() -> None:
    """ボタンクリックがディスプレイ更新に繋がるかを確認"""
    ui_app = CalculatorUI()
    with ui.row():
        ui_app.build()

    # 直接 _handle_click を呼んで、ディスプレイが更新されるか確認
    ui_app._handle_click("5")
    assert ui_app.display_label.text == "5"

    ui_app._handle_click("+")
    ui_app._handle_click("3")
    ui_app._handle_click("=")
    assert ui_app.display_label.text == "8"
