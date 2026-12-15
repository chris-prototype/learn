import os

from openai import OpenAI


def main():
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    )

    # Content is required to choose the model; max_tokens=1 limits the response.
    res = client.chat.completions.create(
        model="openrouter/auto",
        messages=[{"role": "user", "content": "hi"}],
        max_tokens=1,
    )

    usage = res.usage
    if usage:
        print("Model:", res.model)
        print("In:   ", usage.prompt_tokens)
        print("Out:  ", usage.completion_tokens)
        print("Total:", usage.total_tokens)
        print("Reply:", res.choices[0].message.content)


if __name__ == "__main__":
    main()
