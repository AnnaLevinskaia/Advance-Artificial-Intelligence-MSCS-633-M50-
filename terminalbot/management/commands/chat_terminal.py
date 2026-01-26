"""
chat_terminal.py
Run a terminal chat session via:
    python manage.py chat_terminal
"""

from django.core.management.base import BaseCommand

from terminalbot.bot import get_chatbot, train_if_needed


class Command(BaseCommand):
    help = "Start a terminal chat session with ChatterBot."

    def handle(self, *args, **options):
        chatbot = get_chatbot()

        self.stdout.write(self.style.SUCCESS("Training bot (may take a moment the first time)..."))
        train_if_needed(chatbot)

        self.stdout.write(self.style.SUCCESS("\nType messages to chat. Type 'exit' to quit.\n"))

        while True:
            user_text = input("user: ").strip()

            if not user_text:
                continue

            if user_text.lower() in {"exit", "quit"}:
                self.stdout.write(self.style.WARNING("bot: Bye!"))
                break

            bot_response = chatbot.get_response(user_text)
            print(f"bot: {bot_response}")
