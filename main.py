"""Entry point for the DP Bot application."""

from chatbot import DPBot
from utils import print_banner, print_separator


def main() -> None:
    """Launch the chatbot and handle the top-level lifecycle."""
    print_banner()
    bot = DPBot()
    bot.launch()
    print_separator("SESSION END")
    print("\nThank you for chatting with DP Bot. Have a great day!\n")


if __name__ == "__main__":
    main()
