"""Record and replay the calls a LangChain app makes.

LangChain, LangGraph and Deep Agents build their own provider clients, so there
is no client to wrap. Call init() once at startup instead: it records every
OpenAI and Anthropic call in the process. Do not also wrap those clients with adl.
"""

from langchain_openai import ChatOpenAI

from agentdevlabs import init, trace

init(on_call=lambda report: print(report.outcome))

llm = ChatOpenAI(model="gpt-5", stream_usage=True)

with trace("langchain-example"):
    answer = llm.invoke("In one sentence, what is a test fixture?")

print(answer.content)
