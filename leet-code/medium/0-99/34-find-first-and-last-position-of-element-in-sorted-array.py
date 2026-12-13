# Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given
# target value.
#
# If target is not found in the array, return [-1, -1].
#
# You must write an algorithm with O(log n) runtime complexity.

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(value: int) -> int:
            left, right = 0, len(nums)

            while left < right:
                mid = (left + right) // 2

                if nums[mid] < value:
                    left = mid + 1
                else:
                    right = mid

            return left

        start = lower_bound(target)

        if start == len(nums) or nums[start] != target:
            return [-1, -1]

        end = lower_bound(target + 1) - 1
        return [start, end]
