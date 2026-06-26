from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([

    ('system', 'you are an {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}')

])

prompt = chat_template.invoke({'domain' : 'cricket', 'topic' : 'Bat'})

print(prompt)