import itertools
from idlelib.debugobj_r import remote_object_tree_item
from itertools import permutations
from unicodedata import digit


class NextBigger:
    def next_bigger_amel(self, n: int) -> int:
        perms = [''.join(p) for p in itertools.permutations(str(n))]
        perms_int = sorted([int(p) for p in perms])
        max_number = n

        for value in perms_int:
            if value > max_number:
                return value

        return -1

    def next_bigger_chat(self, n: int) -> int:
        digits = list(str(n))
        i = len(digits) - 2

        # Schritt 1: Finde die erste Stelle von rechts, die kleiner ist als der Nachfolger
        while i >= 0 and digits[i] >= digits[i + 1]:
            i -= 1
        if i < 0:
            return -1  # Keine größere Permutation möglich

        # Schritt 2: Finde das kleinste Element rechts von i, das größer ist als digits[i]
        j = len(digits) - 1
        while digits[j] <= digits[i]:
            j -= 1

        # Schritt 3: Tausche sie
        digits[i], digits[j] = digits[j], digits[i]

        # Schritt 4: Dreh den rechten Teil hinter i um
        digits[i + 1:] = reversed(digits[i + 1:])

        return int(''.join(digits))

    def next_bigger(self, n: int) -> int:
        digits = list(str(n))

        position_i = len(digits) - 2
        while position_i >= 0 and digits[position_i] >= digits[position_i + 1]:
            position_i -= 1
        if position_i < 0:
            return -1

        position_j = len(digits) - 1
        while digits[position_j] <= digits[position_i]:
            position_j -= 1

        # Swap
        digits[position_i], digits[position_j] = digits[position_j], digits[position_i]

        digits[position_i + 1:] = reversed(digits[position_i + 1:])
        return int(''.join(digits))