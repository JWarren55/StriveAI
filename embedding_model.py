import numpy as np
from sentence_transformers import SentenceTransformer

class EmbeddingModel:
    def __init__(self, model="sentence-transformers/all-MiniLM-L6-v2"):
        self.embedding_model = SentenceTransformer(model)
                
    def encode(self, text):
        return self.embedding_model.encode(text)
                