class ArrayUtils:
    def upper(self, a_list: list[str]) -> list[str]:
        """
        Uppercases the whole array
        :param a_list:  of string to uppercase
        :return: uppercased array
        """
        return [
            # Mein Code
            # a_list[i].upper()
            # for i in range(0, len(a_list))

            # ChatGPT
            a.upper() for a in a_list
        ]

    def reverse(self, a_list: list[str]) -> list[str]:
        """
        Reverses the list
        :param a_list: a list to be reversed
        :return: reversed list
        """
        # Mein Code
        return [a_list[i] for i in range(len(a_list) - 1, -1, -1)]

    def reverse_generator(self, a_list: list[str]):
        for i in range(len(a_list) - 1, -1, -1):
            yield a_list[i]
