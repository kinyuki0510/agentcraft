# 環境構築手順

## 前提
- uv がインストール済みであること（`uv --version` で確認）

## 手順

```bash
# 1. 依存関係のインストール
make install
# 内部では uv sync を実行する

# 2. 動作確認
make test   # pytest
make lint   # mypy
```

## 初回セットアップ（リポジトリ新規作成時の記録）

```bash
uv init --python 3.12 --no-readme
uv add anthropic
uv add --dev mypy pytest pytest-asyncio
```

## 環境変数

```bash
export ANTHROPIC_API_KEY=sk-...
```

`.env` は使わず、シェルの環境変数で管理する。
