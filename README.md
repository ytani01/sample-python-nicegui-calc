# NiceGUI Calculator (学習用サンプルプロジェクト)

Python 3.13 と NiceGUI を使用した、モダンな Web 電卓アプリです。
単に電卓として動作するだけでなく、NiceGUI の基本的な使い方や、Python におけるクリーンなクラス設計、テスト手法を学ぶためのサンプルとして構築されています。

## 特徴

- **モダンな UI:** NiceGUI によるダークモード対応の洗練されたデザイン。
- **実践的な設計:** 型ヒントを多用したクラス設計、ロジックと UI の分離。
- **教育的機能:** UI の内部構造や、ボタンがどのメソッドを呼び出しているかを確認できるヒント/デバッグ機能を搭載。
- **最新の技術スタック:** Python 3.13, uv, NiceGUI, Ruff, Mypy, Pytest, Loguru。

## セットアップ

このプロジェクトは `uv` を使用して管理されています。

1. **依存関係のインストール**
   ```bash
   uv sync
   ```

## 実行方法

```bash
uv run main.py
```
実行後、ブラウザで `http://localhost:8080` を開いてください。

## 開発とテスト

### テストの実行
```bash
uv run pytest
```

### 静的解析 (Ruff)
```bash
uv run ruff check .
```

### 型チェック (Mypy)
```bash
uv run mypy .
```

## 学習ポイント

- **NiceGUI のレイアウト:** `ui.card`, `ui.grid`, `ui.row`, `ui.column` を使ったコンポーネントの配置方法。
- **イベントハンドリング:** ボタンクリックから計算ロジックへの橋渡し。
- **状態管理:** `Calculator` クラスによる計算状態の保持と UI への反映。
- **TDD (テスト駆動開発):** `src/calculator.py` に対する網羅的な単体テストの実装例。
