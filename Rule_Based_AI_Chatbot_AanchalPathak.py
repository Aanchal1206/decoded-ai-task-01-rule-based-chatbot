# DecodeLabs AI Internship Project 1
# Rule-Based AI Chatbot
# Developed by: Aanchal Pathak

print("=" * 50)
print("🤖 Welcome to DecodeBot!")
print("Type 'help' to see available commands.")
print("Type 'exit' to end the conversation.")
print("=" * 50)

while True:
    user_input = input("\nYou: ").lower().strip()

    # Exit Command
    if user_input in ["exit", "bye", "quit"]:
        print("Bot: Goodbye! Have a great day. 😊")
        break

    # Greetings
    elif user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you. 👋")

    # Asking Name
    elif "your name" in user_input:
        print("Bot: My name is DecodeBot, your AI assistant. 🤖")

    # Asking About AI
    elif "what is ai" in user_input:
        print("Bot: AI stands for Artificial Intelligence. It enables machines to perform tasks that usually require human intelligence.")

    # Asking Time
    elif "time" in user_input:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"Bot: Current time is {current_time}")

    # Asking Date
    elif "date" in user_input:
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print(f"Bot: Today's date is {current_date}")

    # Asking How Are You
    elif "how are you" in user_input:
        print("Bot: I'm functioning perfectly! Thanks for asking. 😊")

    # Help Command
    elif user_input == "help":
        print("\nAvailable Commands:")
        print("- hi / hello / hey")
        print("- how are you")
        print("- what is ai")
        print("- your name")
        print("- date")
        print("- time")
        print("- exit / bye / quit")

    # Thanks
    elif "thank" in user_input:
        print("Bot: You're welcome! 😄")

    # Default Response
    else:
        print("Bot: Sorry, I don't understand that. Try typing 'help'.")