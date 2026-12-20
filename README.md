# Record and replay LLM calls in tests

Small, runnable examples for recording OpenAI and Anthropic calls once and replaying them while you build and test, in Python and JavaScript, with [Agent Dev Labs](https://www.agentdevlabs.com).

**Short answer:** wrap your provider client with `adl()`, or call `init()` once if a framework such as LangChain builds the client for you. The first time your code makes a call, it goes to the provider and the request and answer are stored. When the same call comes again (same model, messages and settings), the stored answer comes back: the provider is not called, so it costs nothing and is the same every time. For tests, record a group of calls once on your machine, then replay only that group in CI: a call with no recording in the group fails with an error naming it, and does not go to the provider.

## What's here

| Example | Shows |
| --- | --- |
| [`python/record_replay_openai.py`](python/record_replay_openai.py) | Wrap an OpenAI client with `adl()` and watch the second run replay |
| [`python/record_replay_anthropic.py`](python/record_replay_anthropic.py) | The same with an Anthropic client |
| [`python/langchain_init.py`](python/langchain_init.py) | `init()` for LangChain, which builds its own clients |
| [`python/test_summarise.py`](python/test_summarise.py) | A pytest test that calls the model, recorded once and replayed in CI |
| [`javascript/record-replay-openai.mjs`](javascript/record-replay-openai.mjs) | Wrap an OpenAI client in Node.js |
| [`javascript/record-replay-anthropic.mjs`](javascript/record-replay-anthropic.mjs) | Wrap an Anthropic client in Node.js |
| [`javascript/summarise.test.mjs`](javascript/summarise.test.mjs) | A `node --test` test that calls the model, recorded once and replayed in CI |
| [`ci/github-actions.yml`](ci/github-actions.yml) | A GitHub Actions job that runs the tests in strict replay |

## Run an example

You need a workspace token. The beta is free: [sign in](https://console.agentdevlabs.com/sign-in) with GitHub or Google, no payment details. The SDK reads the process environment, not a `.env` file, so export the settings (the npm scripts in `javascript/` also load a `.env` file there with `node --env-file`). Never commit a token or a key.

```sh
export AGENT_DEV_LABS_TOKEN=...   # your workspace token
export OPENAI_API_KEY=...         # your provider key stays with your app
export ANTHROPIC_API_KEY=...      # for the Anthropic examples
export AGENT_DEV_LABS_VERBOSE=1   # one line per call, to see what happened
```

Python (3.11 or later):

```sh
cd python
pip install -r requirements.txt
python record_replay_openai.py   # [agentdevlabs] captured
python record_replay_openai.py   # [agentdevlabs] replayed
```

JavaScript (Node 22.12 or later):

```sh
cd javascript
npm install
node record-replay-openai.mjs    # [agentdevlabs] captured
node record-replay-openai.mjs    # [agentdevlabs] replayed
```

Let each run exit on its own: a killed run loses its upload. If the second run says `captured` again, look for something in the prompt that changes between runs, such as a date or an id.

## Tests in CI

1. Record a group once on your machine. Each call the tests make is captured into the group:

   ```sh
   AGENT_DEV_LABS_GROUP=examples AGENT_DEV_LABS_MODE=capture python -m pytest
   AGENT_DEV_LABS_GROUP=examples AGENT_DEV_LABS_MODE=capture node --test
   ```

2. In CI, run the tests through `agentdevlabs replay`. It sets `AGENT_DEV_LABS_MODE=replay`, replays only that group, and exits with your command's exit code, so a recording miss that stops a test fails the run:

   ```sh
   npx agentdevlabs replay --group examples -- python -m pytest
   npx agentdevlabs replay --group examples -- node --test
   ```

In CI, `AGENT_DEV_LABS_TOKEN` must be a replay-only service token, which an owner or admin creates in the console's Access tokens page. Set `OPENAI_API_KEY` to a dummy value such as `replay-only`: the provider SDK needs a key to build a client, but strict replay sends no call to the provider, so no real key belongs in CI. [`ci/github-actions.yml`](ci/github-actions.yml) is a complete job. The CLI comes with the JavaScript SDK and needs Node 22.12 or later, in a Python project too.

## Other frameworks

LangGraph and Deep Agents, and in JavaScript the Vercel AI SDK and Mastra, build their own clients, so like LangChain they need only `init()`: at startup in Python, and in JavaScript first in your entry file, before any import that builds a client. The OpenAI Agents SDK, Pydantic AI (Python only) and the Claude Agent SDK each have a short setup of their own in the [Python SDK](https://console.agentdevlabs.com/docs/python.md) and [JavaScript SDK](https://console.agentdevlabs.com/docs/js.md) docs and in [llms.txt](https://console.agentdevlabs.com/llms.txt). CrewAI isn't supported yet.

## When not to use it

- **Production traffic.** Replay isn't a production cache. Calls from real users always go to the provider and get a fresh answer.
- **Evals.** An eval measures what the model answers now, so it needs fresh calls.
- **Prompt tuning.** Each new version of a prompt is a new call: it goes to your provider and is recorded. The saving starts when you run that version again.

## Read more

- [Docs](https://console.agentdevlabs.com/docs) and the [SDK reference](https://console.agentdevlabs.com/docs/reference)
- [llms.txt](https://console.agentdevlabs.com/llms.txt), setup instructions for coding agents
- [How to stop paying for the same LLM call twice while you build and test](https://www.agentdevlabs.com/blog/stop-paying-for-repeat-llm-calls)
- [How do you make LLM tests deterministic when you can't set temperature to 0?](https://www.agentdevlabs.com/blog/llm-tests-without-temperature-0)
- [LLM API 429 errors in tests and CI: why they happen and how to stop them](https://www.agentdevlabs.com/blog/llm-api-429-errors-tests-ci)
- [What should your tests do when the LLM API goes down?](https://www.agentdevlabs.com/blog/llm-api-outage-tests-ci)
- [How do you test a LangChain, LangGraph or AI SDK app without calling the model every run?](https://www.agentdevlabs.com/blog/test-langchain-ai-sdk-apps-without-calling-the-model)

## License

MIT. See [LICENSE](LICENSE).
