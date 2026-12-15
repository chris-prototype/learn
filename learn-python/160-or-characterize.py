import os
from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)


# do not run on import
if __name__ == "__main__":
    
    # content is required to choose the model; max_tokens=1 limits the response.
    res = client.chat.completions.create(
        model="openrouter/auto",
        messages=[{"role": "user", "content": "hi"}],
        max_tokens=1,
    )

    u = res.usage
    if u:
        print("Model:", res.model)
        print("In:   ", u.prompt_tokens)
        print("Out:  ", u.completion_tokens)
        print("Total:", u.total_tokens)
        print("Reply:", res.choices[0].message.content)
