from collections import Counter


class LetterCounter:
    # def letter_count(self, s: str) -> dict[str, int]:
    #     a_dict = {}
    #     for key in s:
    #         if not key.lower().isalpha():
    #             continue
    #
    #         if a_dict.get(key.lower()) is not None:
    #             a_dict[key.lower()] = a_dict.get(key.lower()) + 1
    #
    #         else:
    #             a_dict[key.lower()] = 1
    #
    #     return a_dict

    def letter_count_no_comprehensions(self, s: str) -> dict[str, int]:
        a_dict = {}
        for c in s:
            c = c.lower()
            if not c.isalpha():
                continue

            a_dict[c] = a_dict.get(c, 0) + 1
        return a_dict

    def letter_count(self, s: str) -> dict[str, int]:
        return dict(Counter(c.lower() for c in s if c.isalpha()))

    def most_common(self, s: str) -> list[tuple[str, int]]:
        return Counter(c.lower() for c in s if c.isalpha()).most_common(3)