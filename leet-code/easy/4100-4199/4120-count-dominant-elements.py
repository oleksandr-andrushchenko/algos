# You are given an integer array nums.
#
# An element in nums is called dominant if it is greater than or equal to the average of its immediate neighbors.
#
# The immediate neighbors of nums[i] are nums[i - 1] and nums[i + 1], when those indices exist.
#
# A single element with no neighbors is considered dominant.
#
# Return the number of dominant elements in nums.

class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n

        count = int(nums[0] >= nums[1]) + int(nums[-1] >= nums[-2])

        for i in range(1, n - 1):
            if 2 * nums[i] >= nums[i - 1] + nums[i + 1]:
                count += 1

        return count
