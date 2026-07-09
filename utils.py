"""Utility helpers for the DP Bot terminal experience."""

from __future__ import annotations

import sys
import time
from typing import Optional

try:
    from colorama import init

    init(autoreset=True)
except ImportError:
    pass


class Colors:
    """ANSI color constants for terminal output."""

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    RESET = "\033[0m"


def print_separator(title: Optional[str] = None) -> None:
    """Print a professional section separator."""
    line = "=" * 48
    if title:
        print(f"\n{Colors.BLUE}{line}{Colors.RESET}")
        print(f"{Colors.WHITE}{title.center(48)}{Colors.RESET}")
        print(f"{Colors.BLUE}{line}{Colors.RESET}")
    else:
        print(f"{Colors.BLUE}{line}{Colors.RESET}")


def print_banner() -> None:
    """Print the DP Bot startup banner and ASCII logo."""
    logo = r"""
    ____  ____  ____  _   _  ____
   |  _ \|  _ \|  _ \| | | |/ ___|
   | | | | |_) | |_) | |_| | |  _
   | |_| |  __/|  __/|  _  | |_| |
   |____/|_|   |_|   |_| |_|\____|
    """
    print(f"{Colors.CYAN}{logo}{Colors.RESET}")
    print_separator()
    print(f"{Colors.MAGENTA}DP BOT{Colors.RESET}")
    print(f"{Colors.WHITE}Advanced Rule-Based AI Chatbot{Colors.RESET}")
    print(f"{Colors.YELLOW}Version 2.0{Colors.RESET}")
    print(f"{Colors.GREEN}Created by Dilshan Pasindu{Colors.RESET}")
    print(f"{Colors.RED}Status : Online{Colors.RESET}")
    print_separator()


def typewriter_effect(text: str, delay: float = 0.01) -> None:
    """Simulate a typing animation for terminal text."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)


def loading_animation(message: str = "Loading", steps: int = 5) -> None:
    """Show a simple loading animation."""
    for _ in range(steps):
        for frame in ["|", "/", "-", "\\"]:
            sys.stdout.write(f"\r{Colors.YELLOW}{message} {frame}{Colors.RESET}")
            sys.stdout.flush()
            time.sleep(0.08)
    print()
