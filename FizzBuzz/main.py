class FizzBuzzer:

    def fizz_buzz(self, num: int) -> list[str]:
        """
        Returns the array based on the following rules. In a range of numbers from 1 until n - if the current number is
        dividable by 3 and 5 then it should be 'FizzBuzz'. If the current number is only dividable by 3 or 5 than the element
        should be 'Fizz' or 'Buzz' correspondingly
        :param num:
        :return: array containing the numbers as string or 'Fizz', 'Buzz' and 'FizzBuzz'
        """

        # ChatGPT Lösung
        return [
            'FizzBuzz' if (i % 3 == 0) and (i % 5 == 0) else
            'Fizz' if (i % 3 == 0) else
            'Buzz' if (i % 5 == 0) else
            str(i)
            for i in range(1, num + 1)
        ]

        # Mein Code
        #
        #
        # if num == 0:
        #     return []
        #
        # result = []
        #
        # for i in range(1, num + 1):
        #     if (i % 3 == 0) and (i % 5 == 0):
        #         result.append('FizzBuzz')
        #     elif i % 3 == 0:
        #         result.append('Fizz')
        #     elif i % 5 == 0:
        #         result.append('Buzz')
        #     else:
        #         result.append(str(i))
        # return result


