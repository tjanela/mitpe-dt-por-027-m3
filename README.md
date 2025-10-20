## Discord Bot PoC with Delegate-based Message Processing

This small Proof of Concept shows a Discord bot that delegates message processing to a pluggable component. The bot listens for messages and, when invoked via a command, forwards the message content to a delegate which returns a response to send back.

## Strategic Summary (HR PoV, as-is)

This PoC showcases a Discord bot that can answer questions and interact with employees in a simple, on-demand way. For HR, it can act as a first point of contact for FAQs (benefits, vacation, policies), onboarding guidance (first steps, documents), internal campaigns (wellbeing, compliance), reminders (performance review deadlines), and intake/triage of requests (e.g., “open a profile change ticket”). Because the AI is triggered via an explicit command, it reduces noise and preserves control over when the bot engages.

- **Potential gains**
  - **Efficiency**: reduces repetitive queries to HR, freeing time for strategic work.
  - **Employee experience**: quick answers in a familiar channel (Discord) improve convenience and engagement.
  - **Faster learning**: enables rapid testing of tone, language, and real needs before deeper integrations.

- **Limitations as-is**
  - **External AI dependency**: variable cost and latency.
  - **No HR system integrations**: cannot perform transactional actions (payroll, ATS, LMS).
  - **Governance/privacy**: requires clear policies; PoC does not include content filters or retention controls.

- **Recommendation**
  - Use this PoC to validate top HR use cases (benefits FAQs, onboarding, reminders) and measure impact (deflection rate, response time, satisfaction) before investing in integrations, content governance, and scalable operations.

### Key Features
- **Delegate pattern** for message processing via `MessageDelegate`
- **OpenAI-backed delegate** using `OpenAIClient`
- Simple built-in commands: `!hello`, `!bye`, `!help`
- AI invocation via: `!bot <message>`

### Project Structure
- `main.py`: App entrypoint, sets up logging, loads env, wires clients and delegate
- `discord_client.py`: Discord client wrapper and event handlers
- `message_delegate.py`: `MessageDelegate` protocol and a simple `EchoDelegate`
- `openai_client.py`: Minimal OpenAI client wrapper
- `openai_message_delegate.py`: Delegate that uses `OpenAIClient`
- `logging_config.py`: Logging setup utilities

### Requirements
- Python 3.13+
- A Discord bot token with Message Content intent enabled
- An OpenAI API key (if using the OpenAI delegate)

Dependencies are managed via `pyproject.toml` and installed with your preferred tool (e.g., `pip`, `poetry`, or `pipx + poetry`).

### Environment Variables
Create a `.env` file at the project root (see `.env.example`):

```env
DISCORD_AUTH_TOKEN=your_discord_bot_token
OPENAI_API_KEY=your_openai_api_key
# Optional
LOG_LEVEL=INFO
```

### Install
Using `poetry` (recommended):

```bash
poetry install
```

Using `pip`:

```bash
pip install -r <(poetry export --without-hashes -f requirements.txt)
```

### Run
With `poetry`:

```bash
poetry run python main.py
```

With `python` directly (ensure deps are installed and `.env` present):

```bash
python main.py
```

### Usage in Discord
- `!help` — lists available commands
- `!hello` — replies with "Hello!"
- `!bye` — replies with "Bye!"
- `!bot <message>` — sends `<message>` to the configured delegate; with the OpenAI delegate enabled, the bot will reply with the model's completion

Notes:
- Messages from the bot itself are ignored.
- The delegate is only used for `!bot <message>` (safe and explicit).

### How It Works
- `DiscordClient` accepts an optional `message_delegate` that implements `process_message(content: str) -> Optional[str]`.
- On `!bot <message>`, the content is passed to the delegate; if a non-empty string is returned, it is sent back to the channel.
- `OpenAIMessageDelegate` calls `OpenAIClient.get_response` to obtain a reply.

### Switch to Echo Delegate (optional)
For a quick local test without OpenAI, you can switch to `EchoDelegate`:

```python
from message_delegate import EchoDelegate

message_delegate = EchoDelegate()
```

### Logging
Configure via `LOG_LEVEL` (e.g., `DEBUG`, `INFO`). See `logging_config.py` for details.

### Troubleshooting
- Ensure the Discord bot has the Message Content intent enabled in the Developer Portal.
- Verify `.env` values are loaded and not `<missing>` in the startup logs.
- Check network access from your environment if OpenAI calls fail.

### AI Disclosure
- Models used: the PoC currently calls OpenAI's `gpt-4o-mini` via `OpenAIClient` to generate responses invoked with `!bot <message>`.
- Prompt engineering: the system prompt and development guidance for this PoC were produced with assistance from:
 - GPT-5 using the meta-prompting technique (i.e., using one model to craft prompts/instructions for another model).
 - Cursor to speed up the PoC development using the "Auto" model flag for the agent capability.
- Data handling: user prompts sent through `!bot` are transmitted to OpenAI's APIs for processing. Avoid sharing sensitive or confidential information. Review OpenAI's data policies before production use.

### License
MIT (for PoC/demo purposes).


