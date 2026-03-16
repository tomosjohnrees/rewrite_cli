from langchain.agents import create_agent

from prompts import REWRITE_PROMPT

def rewrite_text(text: str, type: str) -> str:
  agent = create_agent(
    model="claude-sonnet-4-6",
    system_prompt=REWRITE_PROMPT,
  )

  result = agent.invoke(
    {"messages": [{"role": "user", "content": f"Type: {type}\nText: {text}"}]}
  )

  return result["messages"][-1].content