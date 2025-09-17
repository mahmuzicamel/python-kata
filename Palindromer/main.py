
class Palindromer:
    def is_palindrome(self, string: str) -> bool:
        only_alpha = [s.lower() for s in string if s.isalnum()]
        return only_alpha == only_alpha[::-1]