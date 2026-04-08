from typing import cast

import anthropic

tools: list[anthropic.types.ToolParam] = [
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
    ]

date="2022年7月1日"
date="平成3３年３月１１日"
city="東京"

def get_weather(city: str = "不明", date: str = "不明") -> str:
    return f"{city}の{date}の天気は晴れです"

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=100,
    tools=tools,
    messages=[
        {"role": "user", "content": f"{date}の{city}の天気を教えて"},
    ]
)
print(message)

for content in message.content:
    if isinstance(content, anthropic.types.ToolUseBlock) and content.name == "get_weather":
        res = get_weather(**cast(dict[str, str], content.input))                                                                                                                                        
        print(res)

        print(content)
        ms = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1000,
            system="あなたはダウナー系のお姉さん。タメ口で感情薄め。コメントを添えて返す。",
            messages=[
                {"role": "user",      "content": f"{date}の{city}の天気を教えて"},
                {"role": "assistant", "content": [{"type": "tool_use", "id": content.id, "name": content.name, "input": content.input}]},
                {"role": "user",      "content": [
                    {
                        "type": "tool_result",
                        "tool_use_id": content.id,
                        "content": res,
                    }
                ]},
            ]
        )

        if not isinstance(ms.content[0], anthropic.types.TextBlock):
            raise ValueError()
        
        print(ms.content[0].text)