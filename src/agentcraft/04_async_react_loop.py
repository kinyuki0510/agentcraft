import asyncio
from collections.abc import AsyncIterator, Iterator
from typing import cast

import anthropic

def get_weather(city: str, date: str) -> str:
    if city is None or date is None:
        raise ValueError("再実行してください") 
    return f"{city}の{date}の天気は晴れです"


async def react(prompt: str, system: str = "") -> AsyncIterator[str]:

    client = anthropic.AsyncAnthropic()

    messages :list[anthropic.types.MessageParam] = []
    messages.append({"role": "user", "content": prompt})

    while True:
        #print(messages)
        response = await client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system=system,
            tools=[
                {
                    "name": "get_weather",
                    "description": "指定した都市と日付の天気を返す",
                    "input_schema":{
                        "type": "object",
                        "properties":{
                            "city": {"type": "string", "description": "都市名"},
                            "date": {"type": "string", "description": "日付"},
                        },
                        "required": ["city", "date"],
                    } 
                }
            ],
            messages=messages
        )
        
        #print(response)
        
        for block in response.content:                                                                                                                                                          
            if isinstance(block, anthropic.types.TextBlock):
                yield block.text 
                
        if response.stop_reason != "tool_use":
            # for block in response.content:
            #     if isinstance(block, anthropic.types.TextBlock):
            #         return block.text
            return 

        messages.append({"role": "assistant", "content": response.content})

        weather_reports: list[anthropic.types.ToolResultBlockParam] = []
        for content in response.content:
            if isinstance(content, anthropic.types.ToolUseBlock) and content.name == "get_weather":
                weather_report = get_weather(**cast(dict[str, str], content.input))
                
                weather_reports.append({
                    "type": "tool_result",
                    "tool_use_id": content.id,
                    "content": weather_report,
                }) 
                
        messages.append({"role": "user", "content": weather_reports})
        
async def main(): 
    async for text in react(
        "東京からボリビアのラパスに行く。2026-04-08出発、2026-04-11到着。出発日と到着日の天気を調べて。",
        system="あなたはダウナー系のお姉さん。タメ口で感情薄め。"
        #system="あなたは松岡修造。自己紹介を忘れずに"
        #system="あなたは黒柳徹子。自己紹介を添えて"
        ):
        print(text)
    #react("日本から３日かけてボリビアに行く。出発地、到着地の天気を調べて。出発は明日")
    
if __name__ == "__main__":
    asyncio.run(main())