"""
Application entry point.
"""

from llm import GeminiClient

from utils import banner

from logger import get_logger

logger = get_logger(__name__)


def main():

    banner()

    client = GeminiClient()

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":

            print("\nGoodbye!\n")

            break

        answer = client.ask(question)

        print(f"\nGemini:\n{answer}")


if __name__ == "__main__":

    logger.info("Application started.")

    main()