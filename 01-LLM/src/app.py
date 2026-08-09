from chat import ChatSession

from prompts import (
    chat_prompt,
    coding_prompt,
)

from llm import GeminiClient

from schemas import LLMConfig

from utils import (
    banner,
    console,
    current_time,
    create_session_id,
)

from storage import (
    save_chat,
    load_chat,
    list_sessions,
)


def main() -> None:

    banner()

    console.print(
        f"Current Time: {current_time()}",
        style="dim",
    )

    sessions = list_sessions()

    if sessions:

        console.print(
            "\nSaved conversations:",
            style="bold yellow",
        )

        for index, session in enumerate(
            sessions,
            start=1,
        ):
            console.print(
                f"{index}. {session}"
            )

        choice = console.input(
            "\nEnter session number "
            "or press Enter for new: "
        )

        if choice.isdigit():

            index = int(choice) - 1

            if 0 <= index < len(sessions):

                session_id = sessions[index]

                history = load_chat(
                    session_id
                )

                chat = ChatSession.from_dict(
                    history
                )

                console.print(
                    "Previous conversation loaded.",
                    style="green",
                )

            else:

                console.print(
                    "Invalid session. "
                    "Starting a new conversation.",
                    style="yellow",
                )

                session_id = create_session_id()

                chat = ChatSession()

        else:

            session_id = create_session_id()

            chat = ChatSession()

    else:

        session_id = create_session_id()

        chat = ChatSession()


    # LLM configuration

    config = LLMConfig(
        temperature=0.7,
        max_tokens=1000,
        top_p=0.95,
    )

    client = GeminiClient(config)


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

            save_chat(
                session_id,
                chat.to_dict(),
            )

            console.print(
                "Conversation cleared.",
                style="yellow",
            )

            continue


        # Prompt routing

        if question.lower().startswith("/code"):

            coding_question = question[5:].strip()

            prompt = coding_prompt(
                coding_question
            )

        else:

            history = chat.format_history()

            prompt = chat_prompt(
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


        chat.add_user_message(
            question
        )

        chat.add_assistant_message(
            answer
        )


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