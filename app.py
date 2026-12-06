from .config import JARVIS_NAME, MAX_HISTORY_MESSAGES
from .ollama_client import OllamaClient

SYSTEM_PROMPT = (
    "You are JARVIS, a helpful, clear, safety-conscious personal assistant. "
    "You run locally through Ollama. Do not claim to have performed actions "
    "outside this chat. Ask before any consequential action."
)

def main():
    client = OllamaClient()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    print(f"{JARVIS_NAME} online (local Ollama chat). Type /help for commands.")
    while True:
        try:
            user_text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break
        if not user_text:
            continue
        if user_text.lower() in {"/exit", "/quit"}:
            print("JARVIS: Goodbye.")
            break
        if user_text.lower() == "/help":
            print("Commands: /help, /clear, /exit")
            continue
        if user_text.lower() == "/clear":
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("JARVIS: Conversation memory cleared.")
            continue
        messages.append({"role": "user", "content": user_text})
        try:
            answer = client.chat(messages)
            print(f"\n{JARVIS_NAME}: {answer}")
            messages.append({"role": "assistant", "content": answer})
            # Keep the system prompt plus the most recent messages.
            messages = [messages[0]] + messages[-MAX_HISTORY_MESSAGES:]
        except Exception as exc:
            messages.pop()
            print(f"\nConnection error: {exc}")
            print("Check that Ollama is running and the configured model is installed.")
