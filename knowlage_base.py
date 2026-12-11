class KnowledgeBase:
    def __init__(self):
        self.information = {}
        self.topics = {}
        self.knowledge_unit = {}
        
        self.next_information_id = 0
    
    ## add information to the knowledge base
    def add_information(self, information, source):
        
        ## information adn source must be a string
        if not (isinstance(information, str)) or not (isinstance(source, str)):
            raise TypeError("Information and source must be a string value")
        ## information and source cannot be empty
        if not information.strip() or not source.strip():
            raise ValueError("Information and source cannot be an empty string")
          
        self.next_information_id += 1
        self.information[self.next_information_id] = {
            "information": information, 
            "source": source
        }
    
        return self.next_information_id

    def remove_information(self, information_id):
        try:
            self.information.pop(information_id)
            return information_id
        except KeyError:
            raise KeyError(f"Information ID {information_id} does not exist")

    def search(self):
        pass

    def add_topic(self):
        pass

    def update_mastery(self):
        pass

    def get_topic_mastery(self):
        pass
    
if __name__ == "__main__":
    kb = KnowledgeBase()

id1 = kb.add_information("Glycolysis", "Lecture 1")
id2 = kb.add_information("ATP synthesis", "Lecture 2")

kb.remove_information(id1)

id3 = kb.add_information("Fermentation", "Lecture 3")

print(kb.information)
print(id3)