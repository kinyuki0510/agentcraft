import anthropic 

def ask(prompt: str) -> str:
    client = anthropic.Anthropic()
    message = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=10,
        system="Answer only with 'Yes' or 'No'",
        messages=[
            {"role": "user",      "content": "Is the sky blue?"},                                                    
            {"role": "assistant", "content": "Yes"},                                                                 
            {"role": "user",      "content": "Is a rock soft?"},                                                     
            {"role": "assistant", "content": "No"},                                                                  
            {"role": "user",      "content": "Is fire cold?"},                                                       
            {"role": "assistant", "content": "No"},
            {"role": "user","content": prompt},
        ]
    )
    
    block = message.content[0]
    
    if not isinstance(block, anthropic.types.TextBlock):
        raise ValueError(f"Unexpected block type: {block.type}")
        
    return block.text

if __name__ == "__main__":
    print(ask("Is water a liquid?"))