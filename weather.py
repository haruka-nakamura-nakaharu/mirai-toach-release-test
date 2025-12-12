"""
browser-useの基本的な使用例
Googleで最新の天気予報を調べる
"""
from browser_use import Agent
from browser_use.llm.openai.chat import ChatOpenAI
import asyncio
from dotenv import load_dotenv

# 環境変数を読み込む
load_dotenv()


async def main():
    agent = Agent(
        task="Googleで最新の天気予報を調べてください",
        llm=ChatOpenAI(model="gpt-4o"),
    )
    result = await agent.run()
    print(result)


if __name__ == "__main__":
    asyncio.run(main())

