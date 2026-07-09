# ============================================
# Project 1 - Rule-Based AI Chatbot
# Chatbot Name: DP Bot
# Author: Dilshan Pasindu
# ============================================

print("=" * 50)
print("🤖 Welcome to DP Bot!")
print("Your Friendly Rule-Based AI Chatbot")
print("Type 'help' to see what I can do.")
print("Type 'bye', 'exit', or 'quit' to end the chat.")
print("=" * 50)

while True:
    user = input("\nYou: ").strip().lower()

    # Exit Commands
    if user in ["bye", "exit", "quit"]:
        print("DP Bot: Goodbye! 👋 Have a wonderful day!")
        break

    # Greetings
    elif user in ["hello", "hi", "hey", "good morning", "good evening", "good afternoon"]:
        print("DP Bot: Hello! 😊 How can I help you today?")

    # How are you
    elif user in ["how are you", "how are you?"]:
        print("DP Bot: I'm doing great! Thanks for asking. 😊")

    # Bot Name
    elif user in ["what is your name", "what's your name", "who are you"]:
        print("DP Bot: My name is DP Bot. I'm a simple Rule-Based AI Chatbot.")

    # Creator
    elif user in ["who made you", "who created you", "who developed you"]:
        print("DP Bot: I was created by Dilshan Pasindu as an AI project.")

    # Help
    elif user == "help":
        print("\n========== HELP MENU ==========")
        print("You can ask me things like:")
        print("• Hello")
        print("• Hi")
        print("• How are you?")
        print("• What is your name?")
        print("• Who made you?")
        print("• What can you do?")
        print("• Tell me a joke")
        print("• Thank you")
        print("• Bye")
        print("===============================\n")

    # Capabilities
    elif user in ["what can you do", "what do you do"]:
        print("DP Bot: I can have simple conversations using rule-based logic.")
        print("        Try saying Hello, Help, Joke, Thanks, or Bye.")

    # Thank You
    elif user in ["thanks", "thank you", "thank you so much"]:
        print("DP Bot: You're welcome! 😊 Happy to help.")

    # Time
    elif user in ["what time is it", "time"]:
        print("DP Bot: Sorry, I cannot tell the current time in this version.")

    # Date
    elif user in ["what is today's date", "date", "today"]:
        print("DP Bot: Sorry, I cannot tell today's date in this version.")

    # Weather
    elif user == "weather":
        print("DP Bot: Sorry, I cannot access live weather information.")

    # Age
    elif user in ["how old are you", "your age"]:
        print("DP Bot: I don't have an age. I'm just a computer program!")

    # Favorite Color
    elif user == "favorite color":
        print("DP Bot: I like every color equally! 🌈")

    # Joke
    elif user in ["joke", "Tell me a joke","tell me a joke"]:
        print("DP Bot: Why do programmers prefer dark mode?")
        print("        Because light attracts bugs! 😂")

    # AI
    elif user in ["what is ai", "define ai"]:
        print("DP Bot: AI stands for Artificial Intelligence.")
        print("        It enables computers to perform tasks that normally require human intelligence.")

    # Python
    elif user == "python":
        print("DP Bot: Python is a popular programming language widely used in AI and Machine Learning.")

    # Goodbye
    elif user in ["goodbye", "see you"]:
        print("DP Bot: See you later! Have a great day! 😊")

    # Empty Input
    elif user == "":
        print("DP Bot: Please type something.")

    # Unknown Input
    else:
        print("DP Bot: Sorry, I don't understand that.")
        print("        Please type 'help' to see what I can do.")