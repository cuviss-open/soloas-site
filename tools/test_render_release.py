import unittest

from render_release import replace_block, run


class ReleaseHeadingTests(unittest.TestCase):
    def test_replaces_each_generated_heading_independently(self):
        text = ('<!-- generated-release-heading:start -->\nnew\n'
                '<!-- generated-release-heading:end -->\n'
                '<!-- generated-release-heading:start -->\nold\n'
                '<!-- generated-release-heading:end -->')
        updated = replace_block(text, 'release-heading', 'replacement', 1)
        self.assertIn('start -->\nnew\n<!--', updated)
        self.assertIn('start -->\nreplacement\n<!--', updated)

    def test_generated_content_matches_sources(self):
        run(check=True)


if __name__ == '__main__':
    unittest.main()
