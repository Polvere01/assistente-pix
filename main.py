import os
from anthropic import Anthropic

client = Anthropic(
    # Este é o padrão e pode ser omitido
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
)

message = client.messages.create(
    max_tokens=4096,
    messages=[
        {
            "role": "user",
            "content": "o que é o MED do Pix?",
        }
    ],
    model="claude-opus-5-6",
)

if message.stop_reason != "max_tokens":
    for block in message.content:
        if block.type == "text":
            print(block.text)
else:
    print("limite de token estourado")

print(message.usage)