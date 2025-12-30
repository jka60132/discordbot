# Terminator Discord Bot (Python)

A clean starter template for a Discord bot named **Terminator** using `discord.py` with:
- A simple message response example: user says **hello** → bot replies **"Hi there, how the Terminator can help you?"**
- Slash commands (`/hello`, `/ping`)
- Modular Cogs (`cogs/`)
- Environment-based config (`.env`)

## Requirements
- Python 3.10+ recommended
- A Discord bot token

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create `.env`:
   ```bash
   cp .env.example .env
   ```
   Put your token in `.env`.

3. Run:
   ```bash
   python -m bot
   ```

## Notes
- By default, the bot listens for messages containing "hello" (case-insensitive).
- Slash commands can take a few minutes to appear globally after syncing.
