"""
NiceGUI Calculator - 学習用サンプルプロジェクト
Python 3.13 + NiceGUI で構築された、モダンな
Web電卓アプリのメインモジュールです。
"""

from loguru import logger
from nicegui import ui

from src.calculator import Calculator


class CalculatorUI:
    """
    NiceGUI を使用した電卓の UI コンポーネントを構築・管理するクラス。
    レイアウトの構築、ボタンのクリックイベントの処理、
    および UI の更新を担当します。
    """

    calc: Calculator
    display_label: ui.label | None
    history_column: ui.column | None
    debug_label: ui.label | None
    debug_panel: ui.card | None
    history_placeholder: ui.label | None

    def __init__(self) -> None:
        """UIの状態と計算エンジンの初期化"""
        self.calc = Calculator()
        self.display_label = None
        self.history_column = None
        self.debug_label = None
        self.debug_panel = None
        self.history_placeholder = None

        # ダークモードを標準で有効化
        dark = ui.dark_mode()
        dark.enable()

    def build(self) -> None:
        """
        Web アプリケーション全体の UI レイアウトを構築します。
        """
        with ui.column().classes("w-full items-center py-10"):
            # メインパネル
            card_cls = "w-80 shadow-2xl p-4 bg-slate-100 dark:bg-slate-800"
            with ui.card().classes(card_cls):
                with ui.row().classes("w-full justify-between items-center"):
                    ui.label("NiceGUI Calculator").classes(
                        "text-sm font-bold opacity-50"
                    )

                    # 教育的機能: 内部エンジンの状態を確認するためのスイッチ
                    ui.switch(
                        "Debug",
                        on_change=lambda e: (
                            self.debug_panel.set_visibility(e.value)
                            if self.debug_panel
                            else None
                        ),
                    ).classes("scale-75").props("dense")

                # 数値表示ディスプレイ
                display_container_classes = (
                    "w-full bg-slate-100 dark:bg-slate-900 p-4 mb-4 rounded "
                    "text-right border border-slate-300 dark:border-slate-700"
                )
                with ui.element("div").classes(display_container_classes):
                    self.display_label = ui.label("0").classes(
                        "text-4xl font-mono text-slate-900 dark:text-slate-100 "
                        "overflow-hidden whitespace-nowrap"
                    )
                    self.display_label.tooltip(
                        "Calculator.display_value の値を反映しています"
                    )

                # ボタン配置の構築
                self._build_buttons()

            # デバッグパネル（初期は非表示）
            debug_panel_classes = (
                "w-80 mt-4 bg-amber-50 dark:bg-amber-900/20 "
                "border-amber-200 dark:border-amber-800"
            )
            with ui.card().classes(debug_panel_classes) as self.debug_panel:
                self.debug_panel.set_visibility(False)
                ui.label("Engine State (内部状態)").classes(
                    "text-xs font-bold text-amber-600"
                )
                self.debug_label = ui.label("").classes(
                    "text-[10px] font-mono whitespace-pre "
                    "text-amber-800 dark:text-amber-200"
                )
                self._update_debug_info()

            # 計算履歴のエクスパンダブル
            history_cls = "w-80 mt-4"
            with ui.expansion("計算履歴", icon="history").classes(
                history_cls
            ):
                self.history_column = ui.column().classes("w-full gap-1")
                self.history_placeholder = ui.label(
                    "履歴はここに表示されます"
                ).classes("text-xs italic opacity-50")

    def _build_buttons(self) -> None:
        """電卓のボタンをグリッド状に配置します。"""
        grid = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", "C", "=", "+"],
        ]

        with ui.grid(columns=4).classes("w-full gap-2"):
            for row in grid:
                for label in row:
                    self._create_button(label)

    def _create_button(self, label: str) -> None:
        """
        個別のボタンを作成し、デザインとクリックイベントを設定します。

        Args:
            label: ボタンの文字（"0"-"9", "+", "-", "*", "/", "=", "C"）
        """
        if label.isdigit():
            color = "grey-7"
        elif label == "C":
            color = "negative"
        elif label == "=":
            color = "primary"
        else:
            color = "warning"

        btn = (
            ui.button(
                label,
                on_click=lambda _, btn_l=label: self._handle_click(btn_l),
            )
            .classes("h-12 text-xl font-bold rounded-lg shadow")
                        .props(f"color='orange-6' text-color='black'")
        )

        # 教育的機能: 対応するメソッドをツールチップで表示
        method = self._get_method_name(label)
        btn.tooltip(f"Calculator.{method}() を呼び出して処理します")

    def _get_method_name(self, label: str) -> str:
        """対応するメソッド名を返します。"""
        if label.isdigit():
            return "input_number"
        if label == "C":
            return "clear"
        if label == "=":
            return "calculate"
        return "set_operator"

    def _handle_click(self, label: str) -> None:
        """
        ボタンがクリックされた時のメインの処理フローです。
        """
        logger.debug(f"Button clicked: {label}")

        try:
            if label.isdigit():
                self.calc.input_number(label)
            elif label == "C":
                self.calc.clear()
            elif label == "=":
                # 履歴用の文字列表現を作成
                if self.calc.operator:
                    formula = (
                        f"{self.calc.current_value} {self.calc.operator} "
                        f"{self.calc.display_value}"
                    )
                    self.calc.calculate()
                    result_msg = f"{formula} = {self.calc.display_value}"
                    self._add_to_history(result_msg)
                else:
                    self.calc.calculate()
            else:
                self.calc.set_operator(label)
        except Exception as e:
            logger.error(f"UI Handle Click Error: {e}")
            ui.notify(f"エラーが発生しました: {e}", type="negative")

        # 計算結果とデバッグ情報を UI に反映
        if self.display_label:
            self.display_label.set_text(self.calc.display_value)
            ui.update(self.display_label)
        self._update_debug_info()

    def _update_debug_info(self) -> None:
        """デバッグパネルに表示する内部状態のテキストを更新します。"""
        if self.debug_label:
            info = (
                f"current_value: {self.calc.current_value}\n"
                f"operator:      {self.calc.operator}\n"
                f"waiting:       {self.calc.waiting_for_operand}"
            )
            self.debug_label.set_text(info)

    def _add_to_history(self, entry: str) -> None:
        """
        計算履歴リストに新しい項目を追加します。
        """
        if self.history_column:
            if self.history_placeholder:
                self.history_placeholder.set_visibility(False)
            with self.history_column:
                cls = (
                    "text-sm font-mono border-b dark:border-slate-700 "
                    "w-full py-1"
                )
                ui.label(entry).classes(cls)
        logger.info(f"History added: {entry}")


def main() -> None:
    """アプリケーションのエントリポイント"""
    ui_app = CalculatorUI()
    ui_app.build()
    # ポート 8080 でサーバーを起動
    ui.run(title="NiceGUI Calculator", port=8080, show=False)


if __name__ in {"__main__", "__mp_main__"}:
    main()
