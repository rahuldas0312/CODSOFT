#RULE-BASED CHATBOT
while True:
    user_input = input("User(You): ")
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        print("Bot: Hi!! ")
    elif user_input == "who are you?":
        print("Bot: I am a rule-based chatbot.")
    elif user_input == "what do you do?":
        print("Bot: I give response to your question.")
    elif user_input == "bye":
        print("Bot: Goodbye!!")
    else:
        print("Bot: Invalid Input, I don't understand.")