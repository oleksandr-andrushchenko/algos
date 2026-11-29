# You are given an integer array nums of length n.
#
# An index i is called a peak if all of the following conditions hold:
#
# 0 < i < n - 1
# nums[i] > nums[i - 1]
# nums[i] > nums[i + 1]
# An index i is called a valley if all of the following conditions hold:
#
# 0 < i < n - 1
# nums[i] < nums[i - 1]
# nums[i] < nums[i + 1]
# Return an integer denoting the difference between the sum of all peak values and the sum of all valley values.

class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        difference = 0

        for i in range(1, len(nums) - 1):
            if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
                difference += nums[i]
            elif nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
                difference -= nums[i]

        return difference
