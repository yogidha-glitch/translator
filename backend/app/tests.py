from django.test import TestCase
from .services import split_into_chunks

class ChunkingLogicTests(TestCase):
    def test_short_text(self):
        text = "Hello world. This is a short test."
        chunks = split_into_chunks(text, limit=450)
        self.assertEqual(chunks, ["Hello world. This is a short test."])

    def test_long_text_multiple_sentences(self):
        sentence = "This is a sample sentence for testing. "
        text = sentence * 20  # ~780 characters
        chunks = split_into_chunks(text, limit=450)
        self.assertTrue(len(chunks) > 1)
        for chunk in chunks:
            self.assertLessEqual(len(chunk), 450)

    def test_very_long_single_sentence(self):
        text = "word " * 150  # 750 characters with no periods
        chunks = split_into_chunks(text, limit=450)
        self.assertTrue(len(chunks) > 1)
        for chunk in chunks:
            self.assertLessEqual(len(chunk), 450)

    def test_empty_input(self):
        self.assertEqual(split_into_chunks(""), [])
        self.assertEqual(split_into_chunks("   "), [])

