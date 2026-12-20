// A small piece of app code that calls an LLM, used by summarise.test.mjs.

import OpenAI from 'openai'
import { adl } from 'agentdevlabs'

const client = adl(new OpenAI())

export async function summarise(ticket) {
  const response = await client.chat.completions.create({
    model: 'gpt-5',
    messages: [
      { role: 'system', content: 'Summarise the support ticket in one sentence.' },
      { role: 'user', content: ticket },
    ],
  })

  return response.choices[0].message.content
}
