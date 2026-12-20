"""Record an Anthropic call once, then replay it.

Run it twice with AGENT_DEV_LABS_VERBOSE=1 set. The first run sends the call to
Anthropic and prints "[agentdevlabs] captured". The second run gets the stored
answer back and prints "[agentdevlabs] replayed": Anthropic is not called.
"""

import anthropic

from agentdevlabs import adl, trace

client = adl(
    anthropic.Anthropic(),
    on_call=lambda report: print(report.outcome, report.mode, report.mode_from),
)

with trace("record-replay-anthropic"):
    message = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=200,
        messages=[{"role": "user", "content": "In one sentence, what is a test fixture?"}],
    )

print(message.content[0].text)
