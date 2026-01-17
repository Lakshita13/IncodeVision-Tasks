def chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.")

    responses = {
        "hi": "Hello!",
        "hello": "Hi there!",
        "how are you": "I'm doing great, thank you!",
        "what is your name": "I am an AI Chatbot.",
        "bye": "Goodbye! Have a nice day.",

        "can you help me": "Yes, I can help you with studies, homework, and basic questions.",
        "help me": "Sure! Tell me what you need help with.",
        "what can you do": "I can answer questions, help with homework, and explain concepts.",

        "can you write my homework": "I can help you understand and guide you, but you should write it yourself 😊",
        "help with homework": "Of course! Tell me the subject or question.",
        "can you solve my homework": "Yes, I can help solve problems step by step.",

        "help me study": "Sure! Which subject are you studying?",
        "explain a topic": "Please tell me the topic you want explained."
    }

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "bye":
            print("Chatbot:", responses["bye"])
            break

        # Default reply
        print("Chatbot:", responses.get(
            user_input,
            "Sorry, I didn't understand that. You can ask for help or homework support."
        ))

chatbot()
