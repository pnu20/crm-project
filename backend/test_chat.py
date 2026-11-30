import unittest

from backend.chat import EXAMPLE_TURNS, OUT_OF_SCOPE_AR, OUT_OF_SCOPE_EN, ChatInput, _messages


class ChatExamplesTests(unittest.TestCase):
    def test_in_scope_examples_balance_refusals_and_end_with_a_helpful_reply(self) -> None:
        assistant_replies = [turn["content"] for turn in EXAMPLE_TURNS if turn["role"] == "assistant"]
        refusals = {OUT_OF_SCOPE_AR, OUT_OF_SCOPE_EN}

        self.assertLessEqual(sum(reply in refusals for reply in assistant_replies), len(assistant_replies) // 2)
        self.assertNotIn(assistant_replies[-1], refusals)

    def test_real_question_follows_a_helpful_example(self) -> None:
        messages = _messages(ChatInput(message="كيف أضيف جهة اتصال؟"))

        self.assertNotIn(messages[-2]["content"], {OUT_OF_SCOPE_AR, OUT_OF_SCOPE_EN})
        self.assertEqual(messages[-1], {"role": "user", "content": "كيف أضيف جهة اتصال؟"})


if __name__ == "__main__":
    unittest.main()
