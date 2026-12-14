from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

prompt_template=ChatPromptTemplate.from_messages([
    ("system","You are a friendly {subject} teacher,explain simply in 40 words with real-life example. "),
    ("user","{question}")

])

prompt1=prompt_template.invoke({"subject":"Accounting",
                        "question":"What you mean by debt?"})

prompt2=prompt_template.invoke({"subject":"Psychology",
                        "question":"Tell me one intresting fact about humans which is not aware of anyone?"})
model_name="llama3.2:latest"
llm=ChatOllama(model=model_name)
response1=llm.invoke(prompt1)
response2=llm.invoke(prompt2)

print(response1.content)
print(response2.content)
