import unittest
from pathlib import Path

from src.chatbot import CelebraFormBot


class ChatbotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        project_root = Path(__file__).resolve().parents[1]
        cls.bot = CelebraFormBot(project_root / "data" / "intents.json")

    def test_classifies_package_question(self):
        response = self.bot.respond("Quais pacotes de formatura vocês têm?")
        self.assertEqual(response["intent"], "pacotes")
        self.assertGreaterEqual(response["confidence"], 0.40)

    def test_classifies_payment_question(self):
        response = self.bot.respond("Aceitam PIX para pagamento?")
        self.assertEqual(response["intent"], "pagamento")

    def test_unknown_question_uses_fallback(self):
        response = self.bot.respond("Qual é a receita de pão de queijo?")
        self.assertEqual(response["intent"], "fallback")

    def test_blank_message_uses_fallback(self):
        self.assertEqual(self.bot.respond("   ")["intent"], "fallback")

    def test_dataset_statistics(self):
        self.assertGreaterEqual(self.bot.total_intents, 15)
        self.assertGreaterEqual(self.bot.total_training_phrases, 80)


if __name__ == "__main__":
    unittest.main()
