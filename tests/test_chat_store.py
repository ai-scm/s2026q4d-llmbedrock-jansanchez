import tempfile
import unittest
from pathlib import Path

from app.chat_store import ChatStore


class ChatStoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "chats.sqlite3"
        self.store = ChatStore(self.database_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_messages_persist_and_remain_separate_between_chats(self) -> None:
        first_chat = self.store.create_chat()
        second_chat = self.store.create_chat()
        self.store.add_message(first_chat, "user", "¿Qué es RAG?")
        self.store.add_message(first_chat, "assistant", "RAG recupera información.")

        reopened_store = ChatStore(self.database_path)

        self.assertEqual(
            reopened_store.get_messages(first_chat),
            [
                {"role": "user", "content": "¿Qué es RAG?"},
                {"role": "assistant", "content": "RAG recupera información."},
            ],
        )
        self.assertEqual(reopened_store.get_messages(second_chat), [])

    def test_first_user_message_becomes_chat_title(self) -> None:
        chat_id = self.store.create_chat()
        self.store.add_message(chat_id, "user", "  Explícame\nRAG  ")

        self.assertEqual(self.store.list_chats()[0]["title"], "Explícame RAG")

    def test_delete_chat_also_deletes_its_messages(self) -> None:
        chat_to_delete = self.store.create_chat()
        remaining_chat = self.store.create_chat()
        self.store.add_message(chat_to_delete, "user", "Borrar esta conversación")
        self.store.add_message(remaining_chat, "user", "Conservar esta conversación")

        self.store.delete_chat(chat_to_delete)

        self.assertEqual(
            [chat["id"] for chat in self.store.list_chats()],
            [remaining_chat],
        )
        self.assertEqual(self.store.get_messages(chat_to_delete), [])


if __name__ == "__main__":
    unittest.main()
