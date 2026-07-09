"""Core chatbot logic for the DP Bot application."""

from __future__ import annotations

import random
from datetime import datetime
from typing import Any, Optional

from calculator import Calculator
from games import Games
from history import ConversationHistory
from memory import UserMemory
from responses import ResponseBank
from utils import Colors, print_separator, typewriter_effect


class DPBot:
    """A professional rule-based chatbot with memory, history, and utilities."""

    def __init__(self) -> None:
        self.name: str = "DP Bot"
        self.creator: str = "Dilshan Pasindu"
        self.version: str = "2.0"
        self.memory = UserMemory()
        self.history = ConversationHistory()
        self.responses = ResponseBank()
        self.calculator = Calculator()
        self.games = Games()
        self.stats: dict[str, Any] = {
            "messages": 0,
            "unknown_inputs": 0,
            "commands_used": 0,
            "session_start": datetime.now(),
        }
        self.active_game: Optional[dict[str, Any]] = None

    def launch(self) -> None:
        """Start the interactive chat loop."""
        print_separator("WELCOME")
        self._print_intro_message()
        while True:
            try:
                user_input = input(f"{Colors.CYAN}You{Colors.RESET}: ").strip()
            except EOFError:
                print(f"\n{Colors.YELLOW}Input stream closed. Goodbye!{Colors.RESET}")
                break
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Session interrupted. Goodbye!{Colors.RESET}")
                break

            if not user_input:
                continue

            if self.active_game:
                response = self._handle_active_game(user_input)
            else:
                response = self.handle_message(user_input)

            print(f"{Colors.MAGENTA}{self.name}{Colors.RESET}: {response}")

    def _print_intro_message(self) -> None:
        """Display an introductory help message."""
        intro = (
            "I am DP Bot, your advanced rule-based assistant. "
            "Type 'help' anytime to see available commands."
        )
        typewriter_effect(intro, delay=0.01)
        print()

    def handle_message(self, user_input: str) -> str:
        """Process a user message and return a bot response."""
        self.stats["messages"] += 1
        text = user_input.strip().lower()

        if self._is_exit_command(text):
            self.stats["commands_used"] += 1
            self.history.record(user_input, self.responses.get_farewell())
            return self.responses.get_farewell()

        if self._is_greeting(text):
            self.stats["commands_used"] += 1
            response = self.responses.get_greeting()
            self.history.record(user_input, response)
            return response

        if self._is_thanks(text):
            self.stats["commands_used"] += 1
            response = self.responses.get_thanks()
            self.history.record(user_input, response)
            return response

        if self._is_help_request(text):
            self.stats["commands_used"] += 1
            response = self.responses.get_help_menu(self._format_stats())
            self.history.record(user_input, response)
            return response

        if self._is_bot_info_request(text):
            self.stats["commands_used"] += 1
            response = self.responses.get_bot_info(self.name, self.creator, self.version)
            self.history.record(user_input, response)
            return response

        if self._is_time_request(text):
            self.stats["commands_used"] += 1
            response = self.responses.get_time_info()
            self.history.record(user_input, response)
            return response

        if self._is_memory_request(text):
            self.stats["commands_used"] += 1
            response = self._handle_memory_request(text)
            self.history.record(user_input, response)
            return response

        if self._is_emotion(text):
            self.stats["commands_used"] += 1
            response = self.responses.get_emotion_response(text)
            self.history.record(user_input, response)
            return response

        if self._is_explain_request(text):
            self.stats["commands_used"] += 1
            response = self.responses.get_explanation(text)
            self.history.record(user_input, response)
            return response

        if self._is_fun_request(text):
            self.stats["commands_used"] += 1
            response = self._handle_fun_request(text)
            self.history.record(user_input, response)
            return response

        if self._is_calculator_request(text):
            self.stats["commands_used"] += 1
            response = self._handle_calculator_request(text)
            self.history.record(user_input, response)
            return response

        if self._is_game_request(text):
            self.stats["commands_used"] += 1
            response = self._handle_game_request(text)
            self.history.record(user_input, response)
            return response

        self.stats["unknown_inputs"] += 1
        response = self.responses.get_unknown_response()
        self.history.record(user_input, response)
        return response

    def _handle_memory_request(self, text: str) -> str:
        """Handle memory-related user commands."""
        if "my name is" in text:
            name = text.replace("my name is", "").strip().title()
            if name:
                self.memory.set("name", name)
                return f"I will remember that your name is {name}."
            return "I did not catch your name. Please try again."

        if "remember my name" in text:
            return "Please tell me your name by saying: my name is [your name]."

        if "what is my name" in text:
            name = self.memory.get("name")
            return f"Your name is {name}." if name else "I do not know your name yet."

        if "forget my name" in text:
            self.memory.forget("name")
            return "I have forgotten your name."

        if "remember my hometown" in text:
            return "Please tell me your hometown by saying: my hometown is [place]."

        if "my hometown is" in text:
            hometown = text.replace("my hometown is", "").strip().title()
            if hometown:
                self.memory.set("hometown", hometown)
                return f"I will remember that your hometown is {hometown}."
            return "I did not catch your hometown."

        if "remember my favorite color" in text:
            return "Please tell me your favorite color by saying: my favorite color is [color]."

        if "my favorite color is" in text:
            color = text.replace("my favorite color is", "").strip().title()
            if color:
                self.memory.set("favorite_color", color)
                return f"I will remember that your favorite color is {color}."
            return "I did not catch your favorite color."

        if "remember my profession" in text:
            return "Please tell me your profession by saying: I am a [profession]."

        if "i am a" in text or "i'm a" in text:
            profession = text.replace("i am a", "").replace("i'm a", "").strip().title()
            if profession:
                self.memory.set("profession", profession)
                return f"I will remember that your profession is {profession}."
            return "I did not catch your profession."

        if "remember my age" in text:
            return "Please tell me your age by saying: I am 22 years old."

        if "i am" in text and "years old" in text:
            age = text.split("i am", 1)[1].split("years", 1)[0].strip()
            if age.isdigit():
                self.memory.set("age", age)
                return f"I will remember that you are {age} years old."

        if "what is my hometown" in text:
            hometown = self.memory.get("hometown")
            return f"Your hometown is {hometown}." if hometown else "I do not know your hometown yet."

        if "what is my favorite color" in text:
            color = self.memory.get("favorite_color")
            return f"Your favorite color is {color}." if color else "I do not know your favorite color yet."

        if "what is my profession" in text:
            profession = self.memory.get("profession")
            return f"Your profession is {profession}." if profession else "I do not know your profession yet."

        if "what is my age" in text:
            age = self.memory.get("age")
            return f"You are {age} years old." if age else "I do not know your age yet."

        return "I can remember details like your name, hometown, favorite color, profession, and age."

    def _handle_fun_request(self, text: str) -> str:
        """Handle jokes, quotes, AI facts, and programming facts."""
        if any(keyword in text for keyword in ["joke", "funny", "comic"]):
            return self.responses.get_joke()

        if any(keyword in text for keyword in ["quote", "motivational", "inspire"]):
            return self.responses.get_motivational_quote()

        if any(keyword in text for keyword in ["programming fact", "programming", "code fact"]):
            return self.responses.get_programming_fact()

        if any(keyword in text for keyword in ["ai fact", "artificial intelligence fact"]):
            return self.responses.get_ai_fact()

        if any(keyword in text for keyword in ["computer science fact", "cs fact"]):
            return self.responses.get_cs_fact()

        return self.responses.get_joke()

    def _handle_calculator_request(self, text: str) -> str:
        """Handle arithmetic requests."""
        if text.startswith("calculate"):
            return self.calculator.evaluate(text)
        return "Please use the format: calculate 5+5"

    def _handle_game_request(self, text: str) -> str:
        """Start or manage a mini game session."""
        if "guess number" in text or "guessing game" in text:
            secret, prompt = self.games.start_guess_number()
            self.active_game = {"type": "guess", "secret": secret}
            return prompt

        if "rock paper" in text or "rock-paper-scissors" in text:
            self.active_game = {"type": "rps"}
            return "Let us play Rock Paper Scissors. Choose rock, paper, or scissors."

        if "coin toss" in text or "flip coin" in text:
            return self.games.coin_toss()

        if "dice" in text or "roll dice" in text:
            return self.games.roll_dice()

        return "I can play guess number, rock paper scissors, coin toss, and dice roll."

    def _handle_active_game(self, user_input: str) -> str:
        """Process the active game state and return a response."""
        if not self.active_game:
            return self.responses.get_unknown_response()

        game_type = self.active_game.get("type")
        if game_type == "guess":
            secret = self.active_game.get("secret")
            assert isinstance(secret, int)
            result = self.games.evaluate_guess(secret, user_input)
            self.active_game = None
            return result

        if game_type == "rps":
            result = self.games.play_rock_paper_scissors(user_input)
            self.active_game = None
            return result

        return self.responses.get_unknown_response()

    def _format_stats(self) -> str:
        """Return a formatted statistics summary."""
        duration = datetime.now() - self.stats["session_start"]
        minutes = int(duration.total_seconds() // 60)
        seconds = int(duration.total_seconds() % 60)
        return (
            f"Messages: {self.stats['messages']} | "
            f"Unknown inputs: {self.stats['unknown_inputs']} | "
            f"Commands used: {self.stats['commands_used']} | "
            f"Session duration: {minutes}m {seconds}s"
        )

    @staticmethod
    def _is_exit_command(text: str) -> bool:
        return any(word in text for word in ["bye", "goodbye", "see you", "quit", "exit"])

    @staticmethod
    def _is_greeting(text: str) -> bool:
        return any(word in text for word in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"])

    @staticmethod
    def _is_thanks(text: str) -> bool:
        return any(word in text for word in ["thanks", "thank you", "appreciate it"])

    @staticmethod
    def _is_help_request(text: str) -> bool:
        return "help" in text or "commands" in text

    @staticmethod
    def _is_bot_info_request(text: str) -> bool:
        return any(phrase in text for phrase in ["who are you", "what is your name", "tell me about yourself", "version", "creator", "who created you", "what can you do"])

    @staticmethod
    def _is_time_request(text: str) -> bool:
        return any(phrase in text for phrase in ["current date", "current time", "current day", "current year"])

    @staticmethod
    def _is_memory_request(text: str) -> bool:
        return any(keyword in text for keyword in ["remember", "my name", "my hometown", "favorite color", "profession", "age", "what is my"])

    @staticmethod
    def _is_emotion(text: str) -> bool:
        return any(keyword in text for keyword in ["happy", "sad", "angry", "depressed", "excited", "lonely", "confused", "tired", "stressed", "nervous"])

    @staticmethod
    def _is_explain_request(text: str) -> bool:
        return any(keyword in text for keyword in ["artificial intelligence", "machine learning", "deep learning", "neural networks", "python", "data science", "computer vision", "nlp", "chatgpt", "llm", "generative ai", "rag", "prompt engineering"])

    @staticmethod
    def _is_fun_request(text: str) -> bool:
        return any(keyword in text for keyword in ["joke", "quote", "motivational", "programming fact", "ai fact", "computer science fact", "funny", "inspire", "fact"])

    @staticmethod
    def _is_calculator_request(text: str) -> bool:
        return text.startswith("calculate")

    @staticmethod
    def _is_game_request(text: str) -> bool:
        return any(keyword in text for keyword in ["guess number", "rock paper", "coin toss", "dice", "roll dice", "flip coin"])
