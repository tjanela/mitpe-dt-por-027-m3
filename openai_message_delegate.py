from typing import Optional
from logging_config import get_logger
from message_delegate import MessageDelegate
import openai_client


class OpenAIMessageDelegate(MessageDelegate):
    def __init__(self, openai_client_instance: openai_client.OpenAIClient):
        self._openai = openai_client_instance
        self._logger = get_logger(__name__)

    def process_message(self, content: str) -> Optional[str]:
        if not content or not content.strip():
            return None
        try:
            return self._openai.get_response(content)
        except Exception:
            self._logger.exception("OpenAI delegate failed to get response")
            return None


