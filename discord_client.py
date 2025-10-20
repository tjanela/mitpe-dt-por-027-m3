import discord
from typing import Optional
from logging_config import get_logger, masked
from message_delegate import MessageDelegate

class DiscordClient():
    def __init__(self, message_delegate: Optional[MessageDelegate] = None):
        self.message_delegate = message_delegate
    async def on_ready(self):
        self.logger.info(f'We have logged in as {self.discord_client.user}')

    async def on_message(self, message: discord.Message):
        self.logger.info(f'Message received: {message.content}')
        if message.author == self.discord_client.user:
            return
        # If a delegate is set, use it to process input into an output
        if message.content.startswith('!help'):
            await self.send_help(message)
            return
        if message.content.startswith('!bot '):
            message_content = message.content.replace('!bot ', '')
            if self.message_delegate:
                response = self.message_delegate.process_message(message_content)
                if response:
                    await message.channel.send(response)
                return
        # Fallback simple commands
        if message.content.startswith('!hello'):
            await message.channel.send('Hello!')
        if message.content.startswith('!bye'):
            await message.channel.send('Bye!')

    async def send_help(self, message: discord.Message):
        await message.channel.send("Available commands: !hello, !bye, !bot <message>")

    def init_discord_client(self, discord_auth_token: str):
        self.logger = get_logger(__name__)
        self.logger.info(f"Initializing Discord client with token: {masked(discord_auth_token)}")
        self.discord_auth_token = discord_auth_token
        intents = discord.Intents.default()
        intents.message_content = True
        self.discord_client = discord.Client(intents=intents)
        self.discord_client.on_ready = self.on_ready
        self.discord_client.on_message = self.on_message
        self.discord_client.run(self.discord_auth_token)
