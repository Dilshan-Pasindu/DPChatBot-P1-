"""Response generation and content bank for DP Bot."""

from __future__ import annotations

import random
from datetime import datetime
from typing import List


class ResponseBank:
    """Create rich, reusable response content for the chatbot."""

    def __init__(self) -> None:
        self.greetings = self._build_list(150, ["hello", "hi", "hey", "greetings", "welcome"], ["there", "friend", "buddy", "champion", "human", "partner"])
        self.jokes = self._build_list(150, ["Why did the programmer quit their job? Because they didn't get arrays.", "Why do Java developers wear glasses? Because they don't C#.", "How do you comfort a JavaScript bug? You console it."], ["", "Sure! ", "Here is one: "])
        self.motivational_quotes = self._build_list(150, ["Keep going, your effort matters.", "Small steps still move you forward.", "Consistency beats intensity when you stay patient.", "Progress is progress, no matter how small."], ["", "Remember: ", "Always: "])
        self.ai_facts = self._build_list(100, ["AI can automate repetitive tasks.", "AI improves decision support in many industries.", "AI systems rely on structured patterns and logic.", "AI can analyze data faster than a human team."], ["Fact: ", "Did you know: "])
        self.programming_facts = self._build_list(100, ["Good code is readable and maintainable.", "Testing helps prevent regressions.", "Version control keeps work safe.", "Modular design improves reuse."], ["Fact: ", "Programming tip: "])
        self.cs_facts = self._build_list(100, ["Computer science studies problem solving.", "Algorithms define efficient solutions.", "Data structures organize information.", "Complexity matters in engineering choices."], ["Fact: ", "Insight: "])
        self.unknown_responses = self._build_list(100, ["I did not quite catch that.", "Could you rephrase that?", "I am still learning that command.", "I would love to help, but I need a clearer prompt."], ["", "Please try: "])
        self.emotion_map = {
            "happy": ["That is wonderful! Keep spreading positivity.", "I am glad you are feeling good today.", "Wonderful news! Let that happiness continue."],
            "sad": ["I am sorry you are feeling down. Take a breath and be kind to yourself.", "It is okay to feel sad sometimes.", "I am here with you; things can improve with time."],
            "angry": ["Take a moment to breathe before responding.", "Anger can pass; focus on calm.", "Let us slow things down and think clearly."],
            "depressed": ["I am sorry you are carrying that weight. Reach out to someone you trust.", "Please be gentle with yourself today.", "If this feels overwhelming, consider speaking to a professional support person."],
            "excited": ["That sounds exciting! Enjoy the moment.", "Your excitement is contagious.", "Wonderful! Let that energy guide you."],
            "lonely": ["You are not alone, and I am here with you.", "I can keep you company for a while.", "Sometimes a friendly conversation helps."],
            "confused": ["That is completely okay. Let us take it one step at a time.", "Confusion is part of learning.", "I can help explain things more simply."],
            "tired": ["Try to rest and recharge.", "A short break can help a lot.", "You deserve some rest."],
            "stressed": ["Take one slow breath and pause.", "A calm approach often helps.", "Remember that stress is temporary."],
            "nervous": ["You are not alone; take a steady breath.", "Nerves are normal before new things.", "You can handle this one step at a time."],
        }

    def _build_list(self, size: int, base_phrases: List[str], modifiers: List[str]) -> List[str]:
        """Create a list of at least the requested size using templates."""
        result: List[str] = []
        index = 0
        while len(result) < size:
            phrase = base_phrases[index % len(base_phrases)]
            modifier = modifiers[index % len(modifiers)]
            result.append(f"{modifier}{phrase} [{index + 1}]")
            index += 1
        return result

    def get_greeting(self) -> str:
        """Return a random greeting."""
        return random.choice(self.greetings)

    def get_farewell(self) -> str:
        """Return a random farewell."""
        farewells = [
            "Goodbye! I hope to chat again soon.",
            "Take care and see you next time!",
            "It was a pleasure speaking with you. Bye!",
            "Until next time!",
        ]
        return random.choice(farewells)

    def get_thanks(self) -> str:
        """Return a random thanks response."""
        thanks = [
            "You are very welcome!",
            "Happy to help!",
            "My pleasure.",
            "Thank you for your kind words!",
        ]
        return random.choice(thanks)

    def get_bot_info(self, name: str, creator: str, version: str) -> str:
        """Provide bot information."""
        return (
            f"I am {name}, an advanced rule-based chatbot. "
            f"I was created by {creator}. My current version is {version}. "
            "I can greet users, remember facts, explain AI topics, tell jokes, calculate, play games, and help with statistics."
        )

    def get_help_menu(self, stats: str) -> str:
        """Return a formatted help menu."""
        return (
            "\nAvailable commands:\n"
            "- Greetings: hello, hi, hey\n"
            "- Farewell: bye, goodbye, quit, exit\n"
            "- Thanks: thanks, thank you\n"
            "- Bot info: who are you, version, creator\n"
            "- Memory: remember my name, what is my name, forget my name, remember my hometown, remember my favorite color, remember my profession, remember my age\n"
            "- Time: current date, current time, current day, current year\n"
            "- Fun: joke, quote, programming fact, ai fact, computer science fact\n"
            "- AI knowledge: ask about Artificial Intelligence, Machine Learning, Deep Learning, Neural Networks, Python, Data Science, Computer Vision, NLP, ChatGPT, LLM, Generative AI, RAG, Prompt Engineering\n"
            "- Calculator: calculate 5+5\n"
            "- Games: guess number, rock paper scissors, coin toss, dice roll\n"
            f"- Statistics: {stats}\n"
        )

    def get_time_info(self) -> str:
        """Return date and time information."""
        now = datetime.now()
        return (
            f"Date: {now.strftime('%Y-%m-%d')} | "
            f"Time: {now.strftime('%H:%M:%S')} | "
            f"Day: {now.strftime('%A')} | "
            f"Year: {now:%Y}"
        )

    def get_emotion_response(self, text: str) -> str:
        """Return a response based on detected emotion."""
        for emotion, responses in self.emotion_map.items():
            if emotion in text:
                return random.choice(responses)
        return random.choice(["I hear you.", "Thank you for sharing that with me.", "I appreciate your honesty."])

    def get_explanation(self, text: str) -> str:
        """Explain common AI and programming topics using keywords."""
        topic = self._detect_topic(text)
        if topic == "artificial intelligence":
            return "Artificial Intelligence is the field of building systems that can reason, learn, and make decisions using rules and data."
        if topic == "machine learning":
            return "Machine Learning is a branch of AI that teaches systems to recognize patterns from data."
        if topic == "deep learning":
            return "Deep Learning uses layered neural networks to learn complex patterns from large data sets."
        if topic == "neural networks":
            return "Neural Networks are computing structures inspired by the human brain and used in prediction and pattern recognition."
        if topic == "python":
            return "Python is a clean, readable programming language widely used for automation, web apps, and AI systems."
        if topic == "data science":
            return "Data Science combines statistics, programming, and analysis to extract useful insight from data."
        if topic == "computer vision":
            return "Computer Vision is the field of enabling computers to understand and interpret images and videos."
        if topic == "nlp":
            return "NLP, or Natural Language Processing, focuses on helping computers understand and generate human language."
        if topic == "chatgpt":
            return "ChatGPT is a conversational AI system that responds to prompts using patterns learned from data."
        if topic == "llm":
            return "LLM stands for Large Language Model, a model designed to generate human-like text."
        if topic == "generative ai":
            return "Generative AI creates new content such as text, images, code, and audio based on prompts."
        if topic == "rag":
            return "RAG combines retrieval and generation so a system can ground replies in external knowledge."
        if topic == "prompt engineering":
            return "Prompt Engineering is the practice of crafting clear instructions to get better outcomes from AI systems."
        return "I can explain AI topics such as Artificial Intelligence, Machine Learning, Deep Learning, Neural Networks, Python, Data Science, Computer Vision, NLP, ChatGPT, LLM, Generative AI, RAG, and Prompt Engineering."

    def _detect_topic(self, text: str) -> str:
        """Detect a topic from user input."""
        if "artificial intelligence" in text:
            return "artificial intelligence"
        if "machine learning" in text:
            return "machine learning"
        if "deep learning" in text:
            return "deep learning"
        if "neural" in text:
            return "neural networks"
        if "python" in text:
            return "python"
        if "data science" in text:
            return "data science"
        if "computer vision" in text:
            return "computer vision"
        if "nlp" in text:
            return "nlp"
        if "chatgpt" in text:
            return "chatgpt"
        if "llm" in text:
            return "llm"
        if "generative" in text:
            return "generative ai"
        if "rag" in text:
            return "rag"
        if "prompt" in text:
            return "prompt engineering"
        return ""

    def get_joke(self) -> str:
        """Return a random joke."""
        return random.choice(self.jokes)

    def get_motivational_quote(self) -> str:
        """Return a random motivational quote."""
        return random.choice(self.motivational_quotes)

    def get_programming_fact(self) -> str:
        """Return a random programming fact."""
        return random.choice(self.programming_facts)

    def get_ai_fact(self) -> str:
        """Return a random AI fact."""
        return random.choice(self.ai_facts)

    def get_cs_fact(self) -> str:
        """Return a random computer science fact."""
        return random.choice(self.cs_facts)

    def get_unknown_response(self) -> str:
        """Return a random unknown input response."""
        return random.choice(self.unknown_responses)
