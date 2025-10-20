import dotenv
import os
from logging_config import setup_logging, get_logger, masked
import discord_client
import openai_client
from openai_message_delegate import OpenAIMessageDelegate

dotenv.load_dotenv()

# Initialize logging early
setup_logging()
logger = get_logger(__name__)

discord_auth_token = os.getenv("DISCORD_AUTH_TOKEN")
openai_api_key = os.getenv("OPENAI_API_KEY")

logger.info(
    "Starting app with environment",
    extra={
        "DISCORD_AUTH_TOKEN": masked(discord_auth_token),
        "OPENAI_API_KEY": masked(openai_api_key),
    },
)

if not discord_auth_token:
    logger.warning("DISCORD_AUTH_TOKEN is missing")
if not openai_api_key:
    logger.warning("OPENAI_API_KEY is missing")

openai_client_instance = openai_client.OpenAIClient()
openai_client_instance.init_openai_client(openai_api_key)

message_delegate = OpenAIMessageDelegate(openai_client_instance)

discord_client_instance = discord_client.DiscordClient(message_delegate=message_delegate)
discord_client_instance.init_discord_client(discord_auth_token)