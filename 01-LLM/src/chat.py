"""
Conversation management.
"""

from dataclasses import dataclass, field


@dataclass
class Message:
    role: str
    content: str


@dataclass
class ChatSession:
    history: list[Message] = field(default_factory=list)

    def add_user_message(self, text: str) -> None:
        self.history.append(
            Message(
                role="user",
                content=text,
            )
        )

    def add_assistant_message(self, text: str) -> None:
        self.history.append(
            Message(
                role="assistant",
                content=text,
            )
        )

    def clear(self) -> None:
        self.history.clear()

    def format_history(self) -> str:
        """
        Convert chat history into text.
        """

        conversation = []

        for message in self.history:

            conversation.append(
                f"{message.role.upper()}: {message.content}"
            )

        return "\n".join(conversation)




    def print_history(self):
        print()
        print("-" * 50)
        for message in self.history:
            print(
                f"{message.role}: {message.content}")
        print("-" * 50)


    