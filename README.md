# TalentScout Chatbot

## Overview
The TalentScout Chatbot is an intelligent hiring assistant designed to streamline the recruitment process. It gathers essential candidate information and poses relevant technical questions to assess their qualifications. The chatbot is built using Langchain and features a user-friendly interface powered by Streamlit.

## Project Structure
```
talentscout-chatbot
├── src
│   ├── main.py          # Entry point for the chatbot application
│   ├── agent.py         # Defines the chatbot agent and its logic
│   ├── ui.py            # Streamlit UI implementation
│   ├── tools            # Directory containing various tools for the chatbot
│   │   ├── search_tool.py # Tool for gathering information from external sources  
│   │   └── save_tool.py    # Tool for saving candidate information or responses
│   └── types            # Directory for data models
│       └── response_model.py # Defines data models for structuring chatbot responses
├── requirements.txt      # Lists project dependencies
├── .env                  # Contains environment variables for configuration
└── README.md             # Documentation for the project
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd talentscout-chatbot
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   - Create a `.env` file in the root directory and add your API keys and other configuration settings.

## Usage
1. Run the chatbot application:
   ```
   streamlit run src/ui.py
   ```

2. Open your web browser and navigate to `http://localhost:8501` to interact with the TalentScout Chatbot.

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.