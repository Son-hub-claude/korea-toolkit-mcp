# packages: anthropic httpx
# task: ask Claude a question with tool use
import json

import httpx
from anthropic import Anthropic


def handler(request):
    body = json.loads(request.content)
    answered = any(isinstance(m["content"], list) and m["content"][0].get("type") == "tool_result"
                   for m in body["messages"])
    content = ([{"type": "text", "text": "The answer is 42."}] if answered else
               [{"type": "tool_use", "id": "toolu_1", "name": "multiply", "input": {"a": 6, "b": 7}}])
    return httpx.Response(200, json={
        "id": "msg_1", "type": "message", "role": "assistant", "model": body["model"],
        "content": content, "stop_reason": "end_turn" if answered else "tool_use",
        "stop_sequence": None, "usage": {"input_tokens": 10, "output_tokens": 5}})


client = Anthropic(api_key="test", http_client=httpx.Client(transport=httpx.MockTransport(handler)))

tools = [{"name": "multiply", "description": "Multiply two numbers",
          "input_schema": {"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                           "required": ["a", "b"]}}]
messages = [{"role": "user", "content": "What is 6 x 7?"}]

while True:
    response = client.messages.create(model="claude-sonnet-5-6", max_tokens=1024,
                                      system="Be brief.", tools=tools, messages=messages)
    if response.stop_reason != "tool_use":
        break
    messages.append({"role": "assistant", "content": response.content})
    results = [{"type": "tool_result", "tool_use_id": b.id, "content": str(b.input["a"] * b.input["b"])}
               for b in response.content if b.type == "tool_use"]
    messages.append({"role": "user", "content": results})

print("".join(b.text for b in response.content if b.type == "text"))
print(response.usage)
