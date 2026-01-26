"""
bot.py
Central place to build and configure the ChatterBot instance.

Why separate file?
- Keeps management command clean
- Easier to reuse later (API, web UI, etc.)
"""

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer


def get_chatbot() -> ChatBot:
    chatbot = ChatBot(
        name="TerminalBot",
        storage_adapter="chatterbot.storage.DjangoStorageAdapter",
        logic_adapters=[
            {
                "import_path": "chatterbot.logic.BestMatch",
                "default_response": "I’m not sure I understand. Can you rephrase?",
                "maximum_similarity_threshold": 0.90,
            }
        ],
        read_only=False,
    )
    return chatbot


def train_if_needed(chatbot: ChatBot) -> None:
    trainer = ChatterBotCorpusTrainer(chatbot)
    trainer.train("chatterbot.corpus.english")

