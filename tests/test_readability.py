"""Layout contracts for lessons produced by the daily automation."""
import unittest
from test_daily_update import daily, materi, MERMAID


class ReadabilityTests(unittest.TestCase):
    def test_preparation_is_idempotent_and_preserves_code(self):
        raw = materi(MERMAID + '\n```python\nprint("## not heading")\n```\n')
        topic = {'title': 'DNA', 'folder': 'Biology/DNA'}
        result = daily.prepare_lesson(raw, topic)
        self.assertIn('[Beranda](../../README.md)', result)
        self.assertIn('<summary>Peta materi</summary>', result)
        self.assertIn('[Konsep Utama](#materi-2)', result)
        self.assertIn('<a id="materi-2"></a>\n\n## Konsep Utama', result)
        self.assertIn('```python\nprint("## not heading")\n```', result)
        self.assertEqual(result, daily.prepare_lesson(result, topic))

    def test_duplicate_titles_and_long_paragraphs_rejected_not_code(self):
        base = materi(MERMAID)
        self.assertTrue(any('H1' in p for p in daily.validate_readability(base + '\n# Duplicate\n')))
        self.assertTrue(any('paragraf' in p for p in daily.validate_readability('# Intro\n\n' + 'word ' * 220)))
        self.assertEqual([], daily.validate_readability('# Intro\n\n```text\n' + 'x' * 1500 + '\n```\n'))

    def test_prompt_has_reading_and_interpretation_guidance(self):
        prompt = daily.materi_prompt({'title':'DNA','category':'Biology','year':1}, [])
        for term in ['Inti materi', 'Cara membaca diagram', 'miskonsepsi', 'paragraf']:
            self.assertIn(term, prompt)


if __name__ == '__main__':
    unittest.main()
