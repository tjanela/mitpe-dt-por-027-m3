from typing import Protocol, Optional


class MessageDelegate(Protocol):
    def process_message(self, content: str) -> Optional[str]:
        """Return a response to send back given an incoming message content.

        Return None or empty string to indicate no response should be sent.
        """
        ...


class EchoDelegate:
    def process_message(self, content: str) -> Optional[str]:
        return content


