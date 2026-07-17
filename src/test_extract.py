import unittest
from extractor import *

# still missing the link extractor test
# "This text has a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev) respectively"
class TestExtractor(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
        
    def test_extract_markdown_links(self):
        matchy = extract_markdown_links(
            "This text has a link [to boot dev](https://www.boot.dev) and you suck"
        )
        answer_list = [("to boot dev", "https://www.boot.dev")]
        self.assertListEqual(answer_list, matchy)
        


if __name__ == "__main__":
    unittest.main()     