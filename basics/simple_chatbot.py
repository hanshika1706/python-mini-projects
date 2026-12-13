print("Simple Bot: say hello, or type bye to exit.")

while True:
    message = input("You: ").lower().strip()
    if "hello" in message:
        print("Bot: Hi!")
    elif "bye" in message:
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: I don't understand yet.")
