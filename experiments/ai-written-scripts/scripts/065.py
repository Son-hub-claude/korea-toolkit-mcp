# packages: litellm
# task: call LLMs through LiteLLM with mock responses
import asyncio

import litellm
from litellm import Router, acompletion, completion, token_counter

messages = [{"role": "system", "content": "Be concise."},
            {"role": "user", "content": "What is the capital of Japan?"}]

response = completion(model="gpt-4o-mini", messages=messages, mock_response="Tokyo.")
print(response.choices[0].message.content)
print(response.usage.total_tokens)

stream = completion(model="anthropic/claude-sonnet-5-6", messages=messages,
                    mock_response="Tokyo is the capital.", stream=True)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
print()

router = Router(model_list=[{
    "model_name": "fast",
    "litellm_params": {"model": "openai/gpt-4o-mini", "api_key": "sk-fake", "mock_response": "routed"},
}], num_retries=2)
routed = router.completion(model="fast", messages=messages)
print(routed.choices[0].message.content)


async def main():
    results = await asyncio.gather(*(
        acompletion(model="gpt-4o-mini", messages=messages, mock_response=f"answer {i}") for i in range(3)))
    for r in results:
        print(r.choices[0].message.content)


asyncio.run(main())
print("tokens:", token_counter(model="gpt-4o-mini", messages=messages))
print("supports tools:", litellm.supports_function_calling(model="gpt-4o-mini"))
