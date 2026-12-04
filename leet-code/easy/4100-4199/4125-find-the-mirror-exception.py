# You are given an integer array nums.
#
# An integer in nums is a Mirror Exception if reversing its digits (ignoring leading zeros) produces an integer that is
# not in nums.
#
# Return the value of the Mirror Exception, or -1 if none exists.
#
# It is guaranteed that at most one distinct value in nums is a Mirror Exception, even if it appears multiple times.

class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        values = set(nums)

        for num in values:
            reversed_num = int(str(abs(num))[::-1])
            if num < 0:
                reversed_num = -reversed_num

            if reversed_num not in values:
                return num

        return -1
