def chatbot():
    print("Rule-Based AI Chatbot Started (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ").strip().lower()

        # Greeting handling
        if user_input in ["hi", "hello", "hey"]:
            print("Bot: Hello! How can I assist you today?")

        # Exit handling
        elif user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a great day.")
            break

        # Default response
        else:
            print("Bot: Sorry, I didn't understand that.")

if __name__ == "__main__":
    chatbot()