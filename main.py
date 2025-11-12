from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template = """
    You are an expert chatbot
    
    Answer the question below. 
    
    Here is the conversation history: {context}
    
    Question : {question}
    
    Answer:
    """
model = OllamaLLM(model = "llama3.2")
prompt = ChatPromptTemplate.from_template(template)
chain= prompt | model
    
def handle_conversation():
        context = ""
        print("Welcome to the Chatbot! Type 'q' to quit.")
        while True:
            user_input= input("\nMe: ")
            if user_input.lower()=="q":
                break
            result = chain.invoke({"context": context, "question": user_input})
            print("Bot: ", result)
            context += f"\nUser: {user_input}\nAI: {result}"
    
if __name__ == "__main__":
             handle_conversation()
    
    #handle_conversation()