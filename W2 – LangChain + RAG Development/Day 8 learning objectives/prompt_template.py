
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# 1. Create prompt template
prompt = PromptTemplate.from_template(
    "Explain {language} in simple words."
)

# 2. Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# 3. Create chain
chain = prompt | llm

# 4. Execute chain
response = chain.invoke({
    "language": "Python"
})

# 5. Print response
print(response.content)
