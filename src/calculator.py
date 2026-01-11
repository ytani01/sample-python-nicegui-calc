from loguru import logger


class Calculator:
    """
    電卓の計算ロジックを管理するエンジンクラス。
    UIの状態とは独立しており、純粋な計算処理と状態保持を担当します。
    """

    def __init__(self) -> None:
        """初期状態の設定"""
        self.display_value: str = "0"
        self._current_value: float | None = None
        self._operator: str | None = None
        self._waiting_for_operand: bool = False
        logger.info("Calculator initialized")

    @property
    def current_value(self) -> float | None:
        """現在の保持されている値"""
        return self._current_value

    @property
    def operator(self) -> str | None:
        """現在の演算子"""
        return self._operator

    @property
    def waiting_for_operand(self) -> bool:
        """次の入力を待機している状態か"""
        return self._waiting_for_operand

    def input_number(self, number: str) -> None:
        """
        数値を入力します。

        Args:
            number: 入力された数値の文字列（"0"-"9"）
        """
        if self._waiting_for_operand:
            self.display_value = number
            self._waiting_for_operand = False
        else:
            if self.display_value == "0":
                self.display_value = number
            else:
                self.display_value += number
        logger.debug(f"Input number: {number}, Display: {self.display_value}")

    def set_operator(self, operator: str) -> None:
        """
        演算子（+, -, *, /）を設定します。
        すでに演算子が入力されている場合は、中間結果を計算します。

        Args:
            operator: 設定する演算子
        """
        if self._operator is not None and not self._waiting_for_operand:
            # 前の計算を実行して中間結果を算出
            self._calculate_intermediate()

        self._operator = operator
        try:
            self._current_value = float(self.display_value)
        except ValueError:
            self._current_value = 0.0
            logger.error(f"Invalid display value: {self.display_value}")

        self._waiting_for_operand = True
        logger.info(
            f"Operator set: {operator}, Current Value: {self._current_value}"
        )

    def calculate(self) -> None:
        """
        イコール（=）が押された際に、最終的な計算を実行します。
        """
        if self._operator is None or self._current_value is None:
            return

        self._perform_calculation()
        self._operator = None  # 計算後は演算子をリセット
        self._current_value = None
        self._waiting_for_operand = True
        logger.info(f"Calculation result: {self.display_value}")

    def _calculate_intermediate(self) -> None:
        """
        連続して演算子が押された場合に中間結果を計算します。
        """
        self._perform_calculation()
        try:
            self._current_value = float(self.display_value)
        except ValueError:
            self._current_value = 0.0

    def _perform_calculation(self) -> None:
        """内部的な計算処理の実行"""
        if self._operator is None or self._current_value is None:
            return

        try:
            operand = float(self.display_value)
        except ValueError:
            logger.error(f"Invalid operand: {self.display_value}")
            return

        result: float = 0.0
        try:
            if self._operator == "+":
                result = self._current_value + operand
            elif self._operator == "-":
                result = self._current_value - operand
            elif self._operator == "*":
                result = self._current_value * operand
            elif self._operator == "/":
                if operand == 0:
                    self.display_value = "Error"
                    self._current_value = None
                    self._operator = None
                    self._waiting_for_operand = True
                    logger.error("Division by zero")
                    return
                result = self._current_value / operand
        except Exception as e:
            logger.error(f"Calculation error: {e}")
            self.display_value = "Error"
            return

        # 整数に変換可能な場合は .0 を取り除く
        if result.is_integer():
            self.display_value = str(int(result))
        else:
            self.display_value = str(result)

    def clear(self) -> None:
        """状態をすべてリセットし、表示を 0 に戻します。"""
        self.display_value = "0"
        self._current_value = None
        self._operator = None
        self._waiting_for_operand = False
        logger.info("Calculator cleared")
