import anthropic

def stream_ask(prompt: str) -> None:
    client = anthropic.Anthropic()
    with client.messages.stream(
        model="claude-3-haiku-20240307",
        max_tokens=1000,
        messages=[
            {"role": "user", "content": prompt},
        ]
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
            

if __name__ == "__main__":
    stream_ask("streamで適当な官能小説を返して")