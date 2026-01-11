# Technology Stack - NiceGUI Calculator

## Core Language & Runtime
- **Python:** 3.13 (NiceGUI との互換性と安定性を重視)
- **Framework:** NiceGUI (Web UI フレームワーク)

## Project Management
- **Package Manager:** uv (pyproject.toml を中心としたモダンな依存関係管理)

## Development & Quality Tools
- **Linter & Formatter:** Ruff (高速な静的解析とフォーマット)
- **Type Checker:** Mypy (静的型チェックによる安全性の確保)
- **Git Hooks:** Pre-commit (コミット前の自動品質チェック)
- **Logging:** Loguru (直感的なログ出力)

## Testing Framework
- **Testing:** Pytest
- **Test Scope:** 
    - **Logic Tests:** 計算エンジンのユニットテスト
    - **UI Tests:** NiceGUI のテスト機能（または必要に応じて Playwright）を用いた UI 動作確認
