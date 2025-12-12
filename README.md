# browser-use プロジェクト

browser-useを使用したブラウザ自動操作プロジェクトです。

## セットアップ

### 1. 依存関係のインストール

```bash
pip install -r requirements.txt
playwright install
```

**注意**: Python 3.11以上が必要です。

### 2. 環境変数の設定

`.env.example`をコピーして`.env`ファイルを作成し、APIキーを設定してください。

```bash
cp .env.example .env
```

`.env`ファイルに以下を設定：
- `OPENAI_API_KEY`: OpenAIのAPIキー
- `ANTHROPIC_API_KEY`: AnthropicのAPIキー（オプション）

**注意**: `.env`ファイルの値は引用符で囲む必要はありません。

### 3. テストコードの確認と修正

**重要**: browser-useを使用する際は、**langchainのLLMクラスではなく、browser-useが提供するLLMクラスを使用する必要があります**。

`weather.py`を確認し、以下のように正しいインポートが使用されていることを確認してください：

```python
# ❌ 間違い（動作しません）
from langchain_openai import ChatOpenAI

# ✅ 正しい
from browser_use.llm.openai.chat import ChatOpenAI
```

もし`langchain_openai`からインポートしている場合は、`browser_use.llm.openai.chat`からインポートするように修正してください。

### 4. 動作確認

テストコードを修正したら、以下のコマンドで動作確認を行ってください：

```bash
python weather.py
```

正常に動作すれば、ブラウザが自動的に起動し、Googleで天気予報を検索して結果を表示します。

## 参考資料

- [browser-use公式リポジトリ](https://github.com/browser-use/browser-use)
- [browser-useの基礎理解](https://zenn.dev/gunjo/articles/8450e69537dbb6)

