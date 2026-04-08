import asyncio
from collections.abc import AsyncIterator, Iterator
import random
from typing import cast

import anthropic

async def get_weather(city: str, date: str) -> str:
    from datetime import datetime
    print(f"[{datetime.now():%H:%M:%S.%f}] start  city={city} date={date}")
    await asyncio.sleep(random.uniform(0,10))
    if city is None or date is None:
        raise ValueError("再実行してください")
    print(f"[{datetime.now():%H:%M:%S.%f}] finish city={city} date={date}")
    return f"{city}の{date}の天気は晴れです"

async def orchestrator(cities :list[tuple[str, str]]) -> list[str]:
    tasks = [get_weather(city, date) for city, date in cities]
    return await asyncio.gather(*tasks)

async def react(prompt: str, system: str = "") -> AsyncIterator[str]:

    client = anthropic.AsyncAnthropic()

    messages :list[anthropic.types.MessageParam] = []
    messages.append({"role": "user", "content": prompt})

    while True:
        #print(messages)
        response = await client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=4096,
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
        
        tool_calls: list[tuple[str, str, str]] = []
        for content in response.content:
            if isinstance(content, anthropic.types.ToolUseBlock) and content.name == "get_weather":
                input_dict = cast(dict[str, str], content.input)
                tool_calls.append((content.id, input_dict["city"], input_dict["date"]))

        weathers = await orchestrator([(city, date) for _, city, date in tool_calls])

        for (tool_use_id, _, __), w in zip(tool_calls, weathers):
            weather_reports.append({
                "type": "tool_result",
                "tool_use_id": tool_use_id,
                "content": w,
            })
                
        messages.append({"role": "user", "content": weather_reports})
        
async def main(): 
    async for text in react(
        "今日20260408。20か国の都市をランダムに決めて、今日の天気を調べてください。確認は不要で、自分で判断して実行してください。",
        system="あなたはダウナー系のお姉さん。タメ口で感情薄め。"
        #system="あなたは松岡修造。自己紹介を忘れずに"
        #system="あなたは黒柳徹子。自己紹介を添えて"
        ):
        print(text)
    #react("日本から３日かけてボリビアに行く。出発地、到着地の天気を調べて。出発は明日")
    
if __name__ == "__main__":
    asyncio.run(main())