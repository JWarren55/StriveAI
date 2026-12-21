import sys
from pathlib import Path

# Add the parent directory to the search path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from llm_provider import LLMProvider

llm = LLMProvider("qwen3:1.7b")

response = llm.generate(
    "What is cosine similarity?",
    "You are a computer science tutor. Be concise."
)

print(response)