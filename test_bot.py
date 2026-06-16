"""
Interactive test script for the WhatsApp bot backend
"""

from core.message_handler import handler


def interactive_test():
    """Run an interactive test of the bot"""
    user_id = input("Enter a user ID (default: 'user123'): ").strip() or "user123"

    print(f"\n=== Interactive WhatsApp Bot Test (User: {user_id}) ===\n")

    while True:
        user_input = input("Enter your message (or 'quit' to exit): ").strip()

        if user_input.lower() == "quit":
            print("Exiting test. Thanks for testing!")
            break

        if not user_input:
            print("Please enter a valid input.\n")
            continue

        try:
            response = handler.handle_message(user_id, user_input)
            print(f"\nBot Response:\n{response}\n")
        except Exception as e:
            print(f"Error: {str(e)}\n")


if __name__ == "__main__":
    interactive_test()
