def chatbot_response(user_input):
    text = user_input.lower().strip()  # normalize input

    # Rule 1: Greetings
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    if any(word in text for word in greetings):
        return "Hello! How can I help you today?"

    # Rule 2: Wellbeing check
    if "how are you" in text:
        return "I'm just a program, but I'm doing great! How about you?"

    # Rule 3: Identity question
    if "your name" in text:
        return "I'm a simple rule-based chatbot built for the CodeOrbit AI internship."

    # Rule 4: Gratitude
    if "thank" in text:
        return "You're welcome! Happy to help."

    # Rule 5: Capabilities
    if "what can you do" in text:
        return "I can greet you, answer simple questions, and chat a little."

    # Rule 6: Exit condition
    if text in ["bye", "exit", "quit"]:
        return "EXIT"

    # Fallback: no rule matched
    return "I'm not sure I understand that. Could you rephrase?"


# Main chat loop
print("Chatbot: Hi! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    if response == "EXIT":
        print("Chatbot: Goodbye!")
        break
    print("Chatbot:", response)