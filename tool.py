import json
from pydantic import BaseModel, Field
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import tool
from data_handler import save_to_json_file

# --- Pydantic Models for Tool Input ---

class CandidateInfo(BaseModel):
    full_name: str
    email_address: str
    phone_number: str
    years_of_experience: int
    desired_positions: list[str]
    current_location: str
    tech_stack: list[str]

class SaveToolInput(BaseModel):
    candidate_info: str = Field(description="A JSON string containing all the candidate details.")

# --- Tools ---

# In your tools.py file, within the save_tool function

@tool(args_schema=SaveToolInput)
def save_tool(candidate_info: str):
    """
    Saves a candidate's information (Full Name, Email Address, Phone Number,
    Years of Experience, Desired Position, Current Location, Tech Stack)
    to a database.
    
    Args:
        candidate_info (str): A JSON string containing the candidate's details.
        
    Returns:
        str: A message confirming the data was saved or an error message.
    """
    try:
        # The agent will pass a JSON string, so we need to parse it
        parsed_data = json.loads(candidate_info)
        
        # Call the new function to save to a JSON file
        return save_to_json_file(parsed_data)
        
    except json.JSONDecodeError:
        return "Invalid JSON input. Please provide candidate data in a valid JSON format."
    except Exception as e:
        print(f"ERROR: Failed to save candidate data. Reason: {e}")
        return "I apologize, there seems to be an issue saving your data. I'll need to investigate this further. Please try again later. Thank you for your time."
@tool
def search_tool(query: str) -> str:
    """
    A search tool to find information on the web using DuckDuckGo.
    This is useful for researching tech stacks, interview questions, and general information.
    """
    search = DuckDuckGoSearchRun()
    return search.run(query)

# You can add more tools here, e.g., a wiki tool or a sentiment analysis tool.
# For example:
# @tool
# def sentiment_analyzer(text: str) -> str:
#     """Analyzes the sentiment of a given text."""
#     # ... implementation
#     return "Sentiment: Positive"

# List of all tools to be used by the agent
available_tool = [save_tool, search_tool]