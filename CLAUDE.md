# agentcraft

Anthropic Python SDKを使ってエージェントパターンを学習するリポジトリ。

## 目的
- LangGraph書籍の概念をAnthropicSDKで手書き実装する
- Pythonの穴（ジェネレータ・デコレータ・asyncio・型ヒント）を有機的に習得する

## Do NOT
- LangChain / LangGraph を使うな（概念理解の地図としてのみ使う）
- 説明コメントを過剰に追加するな
- 頼んでいない機能を実装するな

## ディレクトリ構成
```
src/agentcraft/   実装（01〜05のパターン）
tests/            テスト
docs/patterns/    各パターンのドキュメント
docs/plan.md      学習計画・進捗
```

## コマンド
```
make install   # 依存関係インストール
make test      # テスト実行
make lint      # mypy
make run       # 実行（引数で番号指定）
```
