import os
from telethon import TelegramClient, events
from dotenv import load_dotenv
import asyncio

# Load environment variables
load_dotenv()

# Your API credentials
api_id = int(os.getenv('API_ID'))
api_hash = os.getenv('API_HASH')
phone_number = os.getenv('PHONE_NUMBER')

# Create the client
client = TelegramClient('userbot_session', api_id, api_hash)

print("Userbot is starting...")

# Event handler for new messages
@client.on(events.NewMessage)
async def handle_new_message(event):
    # Don't respond to our own messages
    if event.is_private and not event.message.out:
        sender = await event.get_sender()
        print(f"Message from {sender.first_name}: {event.message.text}")
        
        # Auto-reply example
        if event.message.text.lower() in ['hello', 'hi', 'hey']:
            await event.reply(f"Hello {sender.first_name}! 👋")

# Event handler for when the bot starts
@client.on(events.NewMessage(pattern='.start'))
async def start_command(event):
    await event.reply("🤖 Userbot is online!\nUse .help to see available commands")

# Event handler for help command
@client.on(events.NewMessage(pattern='.help'))
async def help_command(event):
    help_text = """
🤖 **Userbot Commands:**

`.start` - Check if bot is online
`.help` - Show this help message
`.ping` - Test response time
`.info` - Get chat information

**Auto-features:**
- Greeting responses
- Message logging
    """
    await event.reply(help_text)

# Event handler for ping command
@client.on(events.NewMessage(pattern='.ping'))
async def ping_command(event):
    start_time = event.message.date
    current_time = await client.get_messages(event.chat_id, limit=1)
    response_time = (current_time[0].date - start_time).total_seconds() * 1000
    await event.reply(f"🏓 Pong! Response time: {response_time:.2f}ms")

# Event handler for info command
@client.on(events.NewMessage(pattern='.info'))
async def info_command(event):
    chat = await event.get_chat()
    if hasattr(chat, 'title'):
        # Group chat
        info_text = f"""
**Chat Info:**
🏷️ Title: {chat.title}
👥 Type: Group
🆔 ID: {chat.id}
        """
    else:
        # Private chat
        info_text = f"""
**Chat Info:**
👤 Name: {chat.first_name} {chat.last_name or ''}
📱 Username: @{chat.username or 'N/A'}
🆔 ID: {chat.id}
📞 Phone: {chat.phone or 'N/A'}
        """
    await event.reply(info_text)

async def main():
    await client.start(phone=phone_number)
    print("Userbot started successfully!")
    print("Press Ctrl+C to stop the bot")
    
    # Get your info
    me = await client.get_me()
    print(f"Logged in as: {me.first_name} (@{me.username})")
    
    # Keep the client running
    await client.run_until_disconnected()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nUserbot stopped by user")
    except Exception as e:
        print(f"An error occurred: {e}")

@client.on(events.NewMessage)
async def message_logger(event):
    if not event.message.out:  # Only log incoming messages
        chat = await event.get_chat()
        chat_name = chat.first_name if hasattr(chat, 'first_name') else chat.title
        print(f"📩 New message in {chat_name}: {event.message.text}")

@client.on(events.NewMessage)
async def auto_reply(event):
    if event.is_private and not event.message.out:
        text = event.message.text.lower()
        
        if 'how are you' in text:
            await event.reply("I'm doing great! Thanks for asking! 😊")
        elif 'thank' in text:
            await event.reply("You're welcome! 😄")
        elif 'bye' in text:
            await event.reply("Goodbye! 👋")