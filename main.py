from agent import ask_agent


def display_menu():
    print("\n===================================")
    print("       PYTHON SIMPLE AI AGENT")
    print("===================================")
    print("1. Ask AI Agent")
    print("2. Exit")
    print("===================================")


def main():
    print("Welcome to Gemini Powered AI Agent!")

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            question = input("\nEnter your question: ").strip()

            if not question:
                print("Please enter a question.")
                continue

            print("\nAI Agent is thinking...\n")

            try:
                answer = ask_agent(question)
                print("AI AGENT RESPONSE:")
                print("------------------")
                print(answer)

            except Exception as error:
                print("An error occurred:", error)

        elif choice == "2":
            print("Thank you for using AI Agent!")
            break

        else:
            print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
