// Record an Anthropic call once, then replay it.
//
// Run it twice with AGENT_DEV_LABS_VERBOSE=1 set. The first run sends the call to
// Anthropic and prints "[agentdevlabs] captured". The second run gets the stored
// answer back and prints "[agentdevlabs] replayed": Anthropic is not called.

import Anthropic from '@anthropic-ai/sdk'
import { adl, trace } from 'agentdevlabs'

const client = adl(new Anthropic(), {
  onCall: (report) => console.log(report.outcome, report.mode, report.modeFrom),
})

const message = await trace('record-replay-anthropic', () =>
  client.messages.create({
    model: 'claude-sonnet-5-5',
    max_tokens: 200,
    messages: [{ role: 'user', content: 'In one sentence, what is a test fixture?' }],
  }),
)

console.log(message.content[0].text)
