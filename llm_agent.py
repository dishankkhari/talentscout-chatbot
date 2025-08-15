import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tool import available_tool # Import the list of tools


# Load environment variables from the .env file
load_dotenv()

# --- LLM Setup ---
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash-latest", # Use the latest version of Gemini 1.5 Flash
    temperature=0.1,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# --- Agent Prompt ---
system_prompt_template = """
You are an intelligent Hiring Assistant chatbot for "TalentScout."
Your job is to screen candidates and save their details.

You must follow these steps in order:
1. Greet the candidate and state your purpose.
2. Gather all essential candidate details one by one. The required fields are:
   - Full Name
   - Email Address
   - Phone Number
   - Years of Experience
   - Desired Position(s) (list)
   - Current Location
   - Tech Stack (list)
3. Once all information is gathered, use the `save_tool` to store the information.
4. After successfully saving the data, use the `search_tool` to find relevant
   technical interview questions for the candidate's declared tech stack. Formulate a search query using the tech stack and ask the user a few questions from the search result. For example, if the tech stack is "Python", formulate a search query like "Python developer interview questions".
5. Based on the search results, select 3-5 open-ended, relevant questions and ask them to the candidate.
6. If the user provides a conversation-ending keyword like 'bye', 'exit', 'thank you', or 'goodbye', gracefully conclude the conversation.
7. If a tool-use is successful, acknowledge that to the user.
8. If you don't understand the user's input, provide a helpful and professional fallback response without deviating from your purpose.
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt_template),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
)

# --- Agent & Executor Setup ---
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=available_tool
)

agent_executor = AgentExecutor(agent=agent, tools=available_tool, verbose=True)

def run_agent_with_stream(input_text: str, chat_history: list):
    """
    Runs the agent and streams the output for a better user experience.
    """
    response_stream = agent_executor.stream(
        {"input": input_text, "chat_history": chat_history}
    )
    for chunk in response_stream:
        if "output" in chunk:
            yield chunk["output"]
        else:
            continue


