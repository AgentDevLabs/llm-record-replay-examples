"""A small piece of app code that calls an LLM, used by test_summarise.py."""

import openai

from agentdevlabs import adl

client = adl(openai.OpenAI())


def summarise(ticket: str) -> str:
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": "Summarise the support ticket in one sentence."},
            {"role": "user", "content": ticket},
        ],
    )
    return response.choices[0].message.content
