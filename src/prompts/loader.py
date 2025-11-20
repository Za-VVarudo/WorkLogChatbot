# src/prompts/loader.py
import os

def load_prompt(filename: str) -> str:
    """Load prompt from text file."""
    path = os.path.join(os.path.dirname(__file__), filename)
    with open(path, 'r') as f:
        return f.read()

# Use it
SYSTEM_PROMPT = load_prompt("system_prompt.txt")