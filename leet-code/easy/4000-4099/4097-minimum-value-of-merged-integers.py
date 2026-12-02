# You are given an integer array nums of even length n.
#
# You have to merge the elements of nums in pairs by merging nums[0] with nums[1], nums[2] with nums[3], and so on,
# until nums[n - 2] with nums[n - 1].
#
# Return the minimum value among all the resulting merged integers.
#
# To merge two integers, concatenate all the decimal digits of the first integer followed by all the decimal digits of
# the second integer.

class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        return min(
            int(str(nums[i]) + str(nums[i + 1]))
            for i in range(0, len(nums), 2)
        )
