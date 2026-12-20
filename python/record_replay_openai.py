"""Record an OpenAI call once, then replay it.

Run it twice with AGENT_DEV_LABS_VERBOSE=1 set. The first run sends the call to
OpenAI and prints "[agentdevlabs] captured". The second run gets the stored
answer back and prints "[agentdevlabs] replayed": OpenAI is not called.
"""

import openai

from agentdevlabs import adl, trace

client = adl(
    openai.OpenAI(),
    on_call=lambda report: print(report.outcome, report.mode, report.mode_from),
)

with trace("record-replay-openai"):
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[{"role": "user", "content": "In one sentence, what is a test fixture?"}],
    )

print(response.choices[0].message.content)
