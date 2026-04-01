print("STUDENT ASSISTANT CHATBOT")
print("Type 'stop' to exit\n")

while True:
    user = input("YOU: ").lower()

    if "hello" in user or "hi" in user:
        print("Hello, how can I help you?\n")

    elif "study" in user or "plan" in user:
        print("Here is a simple study plan for you:")
        print("40 minutes study")
        print("10 minutes revision")
        print("5 minutes break\n")

    elif "revision" in user:
        print("147 is the best formula for revision.")
        print("Study on day 1, revise on same day, then on day 4 and day 7.\n")

    elif "python" in user:
        print("Python is a simple and easy language. Example of loop:")
        print("for i in range(5):")
        print("    print(i)\n")

    elif "motivation" in user:
        print("Start studying by saying 'I will study for just 5 minutes'.")
        print("Because action creates motivation.\n")

    elif "timetable" in user:
        print("Here is a simple timetable:")
        print("1. Morning: Study")
        print("2. Afternoon: Practice")
        print("3. Evening: Revision")
        print("That's it\n")

    elif "stop" in user:
        print("If you have any query, feel free to ask me.")
        print("Goodbye, stay consistent!\n")
        break

    else:
        print("Sorry! I don't understand what you mean.\n")