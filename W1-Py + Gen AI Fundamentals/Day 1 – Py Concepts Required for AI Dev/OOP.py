# Classes and Objects 

class AIModel: 
    def __init__(self, model_name, temperature):
        self.model_name = model_name
        self.temperature = temperature

    def generate_response(self, prompt):
        return f"Generating response from {self.model_name}"

model = AIModel("ChatGPT", 0.7)
print(model.generate_response("explain python"))


# Inheritance 

class BasedModel:
    def generate(self, prompt):
        return NotImplementedError

class OpenAIModel(BasedModel):
    def generate(self, prompt):
        return f" OpenAI response : {prompt}"

class GroqModel(BasedModel):
    def generate(self, prompt):
        return f" Groq response : {prompt}"

Model = GroqModel()
print(Model.generate("What is Rag?"))


# Encapsulation

class ApiClient:
    def __init__(self, api_key):
        self.__api_key = api_key  # private attribute

    def get_api_key(self):
        return self.__api_key

client = ApiClient("my_secret_key")
print(client.get_api_key())  # Accessing the private attribute through a public method

# Abstraction

from abc import ABC, abstractmethod

class LLMProvide(ABC):
    @abstractmethod
    def generate(self, prompt):
        pass

class OpenAI(LLMProvide):

    def generate(self, prompt):
        return f"OpenAI response: {prompt}"

class Groq(LLMProvide):
    def generate(self, prompt):
        return f"Groq response: {prompt}"
    
