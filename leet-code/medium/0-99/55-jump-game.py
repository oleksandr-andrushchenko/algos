# You are given an integer array nums. You are initially positioned at the array's first index, and each element in the
# array represents your maximum jump length at that position.
#
# Return true if you can reach the last index, or false otherwise.

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        farthest = 0

        for i, jump in enumerate(nums):
            if i > farthest:
                return False

            farthest = max(farthest, i + jump)

            if farthest >= len(nums) - 1:
                return True

        return False
