// Record an OpenAI call once, then replay it.
//
// Run it twice with AGENT_DEV_LABS_VERBOSE=1 set. The first run sends the call to
// OpenAI and prints "[agentdevlabs] captured". The second run gets the stored
// answer back and prints "[agentdevlabs] replayed": OpenAI is not called.

import OpenAI from 'openai'
import { adl, trace } from 'agentdevlabs'

const client = adl(new OpenAI(), {
  onCall: (report) => console.log(report.outcome, report.mode, report.modeFrom),
})

const response = await trace('record-replay-openai', () =>
  client.chat.completions.create({
    model: 'gpt-5',
    messages: [{ role: 'user', content: 'In one sentence, what is a test fixture?' }],
  }),
)

console.log(response.choices[0].message.content)
