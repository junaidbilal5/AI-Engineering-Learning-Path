#"""
#Application entry point.
#"""
#
#from llm import GeminiClient
#
#from utils import banner
#
#from logger import get_logger
#
#logger = get_logger(__name__)
#
#
#def main():
#
#    banner()
#
#    client = GeminiClient()
#
#    while True:
#
#        question = input("\nYou: ")
#
#        if question.lower() == "exit":
#
#            print("\nGoodbye!\n")
#
#            break
#
#        answer = client.ask(question)
#
#        print(f"\nGemini:\n{answer}")
#
#
#if __name__ == "__main__":
#
#    logger.info("Application started.")
#
#    main()

from chat import ChatSession

from prompts import build_chat_prompt

from llm import GeminiClient

from utils import banner


def main():

    banner()

    client = GeminiClient()

    chat = ChatSession()

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            break


        if question.lower() == "history":

            chat.print_history()

            continue


        if question.lower() == "clear":

            chat.clear()

            print("Conversation cleared.")

            continue


        history = chat.format_history()

        prompt = build_chat_prompt(
            history,
            question,
        )

        answer = client.ask(prompt)

        print("\nAssistant:\n")

        print(answer)

        chat.add_user_message(question)

        chat.add_assistant_message(answer)


if __name__ == "__main__":
    main()