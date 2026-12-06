from datetime import datetime


def basic_chatbot() -> None:
    print("ChatBot: Hello! I am a simple rule-based assistant. Type 'bye' to exit.")

while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["hi", "hello", "hey"]:
            print("ChatBot: Hi there! How can I help you today?")
        elif "how are you" in user_input:
            print("ChatBot: I'm doing great, thanks for asking! Ready to help you.")
        elif "your name" in user_input:
            print("ChatBot: I am CodeAlpha Bot, built using Python!")
        elif "time" in user_input:
            current_time = datetime.now().strftime("%I:%M %p")
            print(f"ChatBot: The current time is {current_time}.")
        elif "date" in user_input:
            current_date = datetime.now().strftime("%B %d, %Y")
            print(f"ChatBot: Today's date is {current_date}.")
        elif "help" in user_input:
            print("ChatBot: You can ask me about my name, the current time, today's date, or type 'bye' to exit.")
        elif user_input in ["bye", "exit", "quit"]:
            print("ChatBot: Goodbye! Have a productive day ahead.")
            break
        else:
            print("ChatBot: I'm sorry, I didn't understand that. Type 'help' to see what I can do.")


if __name__ == "__main__":
    basic_chatbot()