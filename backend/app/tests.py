import hashlib
from unittest.mock import patch
from django.test import TestCase
from .models import Translation
from .services import split_into_chunks, translate_text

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
        
class TranslationServiceTests(TestCase):
    @patch("app.services.Translator")
    def test_translate_cache_miss_calls_api(self, mock_translator):
        mock_instance = mock_translator.return_value
        mock_instance.translate.return_value = "Hola"

        result, key, from_cache = translate_text("Hello", "es")

        self.assertEqual(result, "Hola")
        self.assertFalse(from_cache)
        mock_instance.translate.assert_called_once_with("Hello")

    @patch("app.services.Translator")
    def test_translate_cache_hit_skips_api(self, mock_translator):
        text = "Hello"
        lang = "es"
        expected_key = hashlib.sha256(f"{lang}:{text}".encode()).hexdigest()
        Translation.objects.create(
            source_text=text,
            translated_text="Hola desde cache",
            target_lang=lang,
            text_hash=expected_key,
        )

        result, key, from_cache = translate_text(text, lang)

        self.assertEqual(result, "Hola desde cache")
        self.assertTrue(from_cache)
        mock_translator.assert_not_called()