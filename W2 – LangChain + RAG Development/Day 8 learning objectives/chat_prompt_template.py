
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# 1. Create chat prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an experienced {role} teacher."),
    ("human", "Explain {topic} in simple words.")
])

# 2. Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# 3. Create chain
chain = prompt | llm

# 4. Execute chain
response = chain.invoke({
    "role": "Python",
    "topic": "Decorators"
})

# 5. Print AI response
print(response.content)
