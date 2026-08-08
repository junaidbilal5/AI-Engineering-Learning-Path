from chat import ChatSession

from prompts import build_chat_prompt

from llm import GeminiClient

from utils import (
    banner,
    console,
    current_time,
    create_session_id,
)

from storage import save_chat


def main() -> None:

    banner()

    console.print(
        f"Current Time: {current_time()}",
        style="dim",
    )

    session_id = create_session_id()

    client = GeminiClient()

    chat = ChatSession()

    while True:

        question = console.input(
            "\n[bold white]You:[/bold white] "
        )

        if question.lower() == "exit":
            break


        if question.lower() == "history":

            chat.print_history()

            console.print(
                f"Current Time in History: "
                f"{current_time()}",
                style="dim",
            )

            continue


        if question.lower() == "clear":

            chat.clear()

            console.print(
                "Conversation cleared.",
                style="yellow",
            )

            continue


        history = chat.format_history()

        prompt = build_chat_prompt(
            history,
            question,
        )


        try:

            answer = client.ask(prompt)

        except Exception as error:

            console.print(
                str(error),
                style="bold red",
            )

            continue


        console.print(
            "\nAssistant:\n",
            style="bold cyan",
        )

        console.print(
            answer,
            style="cyan",
        )


        chat.add_user_message(question)

        chat.add_assistant_message(answer)


        save_chat(
            session_id,
            chat.to_dict(),
        )

        console.print(
            "Conversation saved.",
            style="green",
        )


if __name__ == "__main__":
    main()