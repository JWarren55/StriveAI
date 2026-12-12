import numpy as np

def cosine_similarity(a, b):
        if len(a) != len(b):
                raise ValueError("Vectors must have the same length")
        
        ## magnitude of A and B
        mag_a = np.linalg.norm(a)
        mag_b = np.linalg.norm(b)

        if mag_a == 0 or mag_b == 0:
            raise ValueError("Cannot calculate cosine similarity with a zero vector")
        
        return (np.dot(a, b) /
                (mag_a * mag_b) )