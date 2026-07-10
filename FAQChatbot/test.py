from chatbot import get_response

print("AI FAQ Chatbot")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    answer = get_response(question)

    print("Bot:", answer)
    print()