from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv() # load environment variables from .env file

@tool
def calculator(a: float, b:float) -> str:
    """Useful for performing basic arithmetic calculations with numbers"""
    print("Tool called: calculator ")
    return f"The sum of {a} and {b} is {a + b}, the difference is {a - b}, the product is {a * b}, and the quotient is {a / b if b != 0 else 'undefined (cannot divide by zero)'}."

@tool
def say_hello(name: str) -> str:
    """Says hello to the given name."""
    print("Tool called: say_hello ")
    return f"Hello, {name}!"

def main():
    model = ChatOpenAI(temperature = 0) # Initialize the language model, how random it is, in this case we don't want randomness at all

    tools = [calculator, say_hello] # List of tools available to the agent
    agent_executor = create_react_agent(model, tools) # Create the ReAct agent with the model and tools

    print("Welcome to the ReAct Agent! Type 'exit' to quit.")
    print("You can ask me questions or give me tasks to perform.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == 'exit':
            break

        print("\nAssistant: ", end="") # end tells it to print without newline "Assistant: ......."
        for chunk in agent_executor.stream( # streaming message from the user input to the agent
            {"messages": [HumanMessage(content=user_input)]}
        ):
            
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="", flush=True) # flush=True forces the output to be printed immediately
        print()  # Print a newline after the assistant's response   

if __name__ == "__main__": # a simple convention to run the main function
    main()