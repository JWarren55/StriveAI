import numpy as np
# from sentence_transformers import SentenceTransformer

from knowlage_base import KnowledgeBase
from llm_provider import LLMProvider
from generation_service import GenerationService
from llm_provider import LLMProvider

llm = LLMProvider("qwen3:1.7b")

# model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

kb = KnowledgeBase()
kb.add_information("Strive AI is a program to teach users.", "Strive AI Introduction")
kb.add_information("Strive AI goal to to raise user comprehension of topics.", "Strive AI Introduction")
kb.add_information("Strive AI goal is to long term information acquisition over short term memorization.", "Strive AI Introduction")
kb.add_information("Strive AI will ask questions to estimates a users ability.", "Strive AI Introduction")

strive = GenerationService(llm, kb)

print(strive.answer_question("What is Strive AI"))