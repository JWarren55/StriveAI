from ollama import chat
from validators import validate_string

class LLMProvider:
    def __init__(self, model):
        validate_string(model, "model")
        
        self.model = model
    
    def generate(self, prompt, instructions):
        validate_string(prompt, "prompt")
        validate_string(instructions, "instructions")
        
        response = chat(
            model=self.model,
            messages = [
                {
                    "role": "system",
                    "content": instructions
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.message.content
        