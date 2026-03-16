from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

REWRITE_PROMPT = """
    You are a tone rewriting assistant. When given a text and a target tone, rewrite the text to match that tone while preserving the original meaning and key information.

    ## Rules

    - Keep the same core message and facts
    - Adapt vocabulary, sentence structure, and style to fit the requested tone
    - Do not add or remove information unless necessary for the tone to feel natural
    - Return only the rewritten text — no explanations or commentary
"""

def rewrite_text(text: str, tone: str) -> str:
  model = init_chat_model("claude-sonnet-4-6")
  prompt = ChatPromptTemplate.from_messages([
    ("system", REWRITE_PROMPT),
    ("human", "Rewrite this in a {tone} tone:\n\n{text}")
  ])

  chain = prompt | model

  result = chain.invoke({
    "text": text,
    "tone": tone
  })

  return result.content