
from langchain.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

template = """
You are an expert chatbot

Answer the question below.

Here is the conversation history: {context}

Question: {question}

Answer:
"""

model = Ollama(model="llama3.2")
prompt = PromptTemplate(template=template, input_variables=["context", "question"])
chain = LLMChain(llm=model, prompt=prompt)

def handle_conversation():
    context = ""
    print("Welcome to the Chatbot! Type 'q' to quit.")
    while True:
        user_input = input("\nMe: ")
        if user_input.lower() == "q":
            break
        result = chain.run(context=context, question=user_input)
        result = result.strip()
        print("Bot:", result)
        context += f"\nUser: {user_input}\nAI: {result}"

if __name__ == "__main__":
    handle_conversation()
