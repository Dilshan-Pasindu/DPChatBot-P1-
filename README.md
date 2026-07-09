# DP Bot - Advanced Rule-Based AI Chatbot

## Overview
DP Bot is a professional, modular, rule-based chatbot implemented in Python. It uses conditionals, dictionaries, functions, loops, and object-oriented design to deliver a polished conversational experience without relying on machine learning, NLP libraries, or external AI APIs.

## Features
- Greeting and farewell handling
- Memory for user details using JSON persistence
- Conversation history saved to disk
- Emotion detection with varied responses
- AI topic explanations
- Jokes, motivational quotes, programming facts, AI facts, and computer science facts
- Calculator support for basic arithmetic
- Mini games such as guess number, rock-paper-scissors, coin toss, and dice roll
- Help menu and session statistics
- Colorized terminal UI with typing and loading effects

## Folder Structure
- main.py: Application entry point
- chatbot.py: Core chatbot logic
- responses.py: Response generation and content bank
- memory.py: Persistent memory utilities
- history.py: Conversation history persistence
- calculator.py: Arithmetic evaluator
- games.py: Mini games
- utils.py: Terminal styling and helper functions
- data/users.json: Stored user memory
- data/chat_history.txt: Saved chat history
- assets/logo.txt: ASCII logo asset

## Installation
1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run
```bash
python main.py
```

## Screenshots
Placeholder for screenshots.

## Future Improvements
- Add more advanced rule-based intent detection
- Expand memory and personalization
- Add file-based settings and themes
- Improve the terminal interface

## License
This project is intended for educational and internship demonstration purposes.

## Author
Dilshan Pasindu
