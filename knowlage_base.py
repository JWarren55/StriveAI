from embedding_model import EmbeddingModel
from vector_utils import cosine_similarity
from validators import validate_string, validate_positive_integer, validate_numeric_range

class KnowledgeBase:
    def __init__(self):
        self.encoder = EmbeddingModel()
        
        self.information = {}
        self.topics = {}
        self.knowledge_units = {}
        
        self.next_information_id = 0
    
    ## add information to the knowledge base
    def add_information(self, information, source):
        
        ## validate input
        validate_string(information, "information")
        validate_string(source, "information source")
        
        ## prepare and store data to be stored
        embedding = self.encoder.encode(information)
        self.next_information_id += 1
        
        self.information[self.next_information_id] = {
            "information": information, 
            "source": source,
            "embedding": embedding
        }
    
        return self.next_information_id

    def remove_information(self, information_id):
        try:
            self.information.pop(information_id)
            return information_id
        except KeyError:
            raise KeyError(f"Information ID {information_id} does not exist")

    def search(self, question, return_size, min_similarity=0.5):
        ## validate input
        validate_string(question, "question")
        validate_positive_integer(return_size, "return size")
        validate_numeric_range(min_similarity, "min similarity", -1, 1)
        
        ## find information relating to a question
        q_embeddings = self.encoder.encode(question)
        similarities = []
        
        for id, values in self.information.items():
            ## Get the similarities of information and question
            sim = cosine_similarity(q_embeddings, values["embedding"])
            if sim >= min_similarity:
                similarities.append((id, sim))
        
        ## sort index from most to least similar
        top_k_results = sorted(similarities, key=lambda information: information[1], reverse=True)[:return_size]
    
        ## context given to AI
        results = []
    
        for id, similarity in top_k_results:
            info = self.information[id]["information"]
            ## Build context
            results.append({
                "id": id,
                "information": info,
                "source": self.information[id]['source'],
                "similarity": float(similarity)
            })
        
        return results

    def add_topic(self):
        pass

    def update_mastery(self):
        pass

    def get_topic_mastery(self):
        pass
    
if __name__ == "__main__":
    kb = KnowledgeBase()

    note_id = kb.add_information(
        "ATP synthase uses a proton gradient.",
        "Lecture 1"
    )

    print(kb.information[note_id]["information"])
    print(kb.information[note_id]["embedding"].shape)