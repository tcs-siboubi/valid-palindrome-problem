import unittest
from valid_palindrome_app import is_palindrome  # Replace `valid_palindrome_app` with the actual module name

class TestIsPalindrome(unittest.TestCase):
    def test_valid_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_invalid_palindrome(self):
        self.assertFalse(is_palindrome("race a car"))

    def test_empty_string(self):
        self.assertTrue(is_palindrome(" "))

    def test_single_character(self):
        self.assertTrue(is_palindrome("a"))

    def test_non_alphanumeric_characters_only(self):
        self.assertTrue(is_palindrome("!!!"))

    def test_mixed_case_palindrome(self):
        self.assertTrue(is_palindrome("Madam"))

    def test_mixed_case_non_palindrome(self):
        self.assertFalse(is_palindrome("Hello"))

if __name__ == '__main__':
    unittest.main()