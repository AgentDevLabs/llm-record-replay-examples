// A test that calls the model through summarise().
//
// Record it once on your machine, into a group:
//   AGENT_DEV_LABS_GROUP=examples AGENT_DEV_LABS_MODE=capture node --test
//
// Then replay only that group, as CI does. A call with no recording in the group
// fails with an error naming it, and does not go to the provider:
//   npm run test:replay

import assert from 'node:assert/strict'
import { test } from 'node:test'

import { summarise } from './summarise.mjs'

const TICKET = 'I was charged twice for my March invoice. Please refund one of the charges.'

test('the summary mentions the double charge', async () => {
  const summary = (await summarise(TICKET)).toLowerCase()

  assert.ok(summary.includes('charge') || summary.includes('refund'))
})
