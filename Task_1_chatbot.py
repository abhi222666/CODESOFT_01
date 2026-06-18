import re
from datetime import datetime

RULES = [
    (
        ["hello", "hi", "hey", "howdy"],
        "Hey there! How can I help you today?"
    ),
    (
        ["how are you", "how do you do", "how's it going"],
        "I'm just a bot, but I'm running great! How about you?"
    ),
    (
        ["weather"],
        "I can't check real-time weather, but I hope it's sunny where you are!"
    ),
    (
        ["time", "what time"],
        None
    ),
    (
        ["your name", "who are you", "what are you"],
        "I'm RuleBot — a chatbot that responds using predefined rules and pattern matching!"
    ),
    (
        ["joke", "funny", "laugh"],
        "Why do programmers prefer dark mode? Because light attracts bugs!"
    ),
    (
        ["nice", "good"],
        "Thanks! Let me know if you need anything else."
    ),
    (
        ["bye", "goodbye", "see you", "cya"],
        "Goodbye! It was nice chatting with you."
    ),
    (
        ["help", "what can you do"],
        "You can ask me about: weather, time, jokes, my name, or just say hello!\n"
        "You can also quit by typing 'bye'."
    ),
    (
        ["thanks", "thank you", "ty"],
        "You're welcome! Let me know if you need anything else."
    ),
    (
        ["age", "how old"],
        "I was just created — so I'm pretty new around here!"
    ),
]

# Default reply when no rule matches
FALLBACK = "Hmm, I don't have a rule for that yet. Try asking something else!"


def get_response(user_input: str) -> str:
    text = user_input.lower().strip()

    for patterns, response in RULES:
        for pattern in patterns:
            if re.search(re.escape(pattern), text):
                if response is None:
                    return f"The current time is: {datetime.now().strftime('%I:%M %p')}"
                return response

    return FALLBACK


def chat():
    print("         Welcome to RuleBot!")
    print(" (type 'bye' or 'quit' to exit)")

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

        if not user_input:
            continue

        response = get_response(user_input)
        print(f"Bot: {response}")
        
        if any(kw in user_input.lower() for kw in ["bye", "goodbye", "quit", "exit"]):
            break


if __name__ == "__main__":
    chat()
