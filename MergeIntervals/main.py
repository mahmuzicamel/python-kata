class MergeIntervals:
    # merge_intervals([(1, 3), (2, 6), (8, 10), (9, 18)])
    # → [(1, 6), (8, 18)]

    # result_list = [(1, 3)]
    # (2, 6) -> [(1, 6)]
    # (8, 10) -> [(1, 6), (8, 10)]
    # (9, 18) -> [(1, 6),]

    def merge_intervals(self, intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
        result_list: list[tuple[int, int]] = []

        # sort tuples
        intervals = sorted(intervals, key=lambda x: x[0])

        # get first element
        if len(intervals) >= 1:
            result_list.append(intervals.pop(0))

        for interval in intervals:
            added = False
            for index in range(0, len(result_list)):
                result = result_list[index]
                if self.in_range(interval[0], result):
                    result_list[index] = (result[0], interval[1])
                    added = True


            if not added:
                result_list.append(interval)

        return result_list

    def in_range(self, number, a_tuple: tuple[int, int]):
        return a_tuple[0] <=number <= a_tuple[1]
