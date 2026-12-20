# Given a collection of numbers, nums, that might contain duplicates, return all possible unique permutations in any
# order.

from collections import Counter


class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        counts = Counter(nums)
        result = []
        path = []

        def backtrack() -> None:
            if len(path) == len(nums):
                result.append(path.copy())
                return

            for num in counts:
                if counts[num] == 0:
                    continue

                counts[num] -= 1
                path.append(num)

                backtrack()

                path.pop()
                counts[num] += 1

        backtrack()
        return result
