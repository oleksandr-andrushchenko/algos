# You are given an integer array nums.
#
# A subarray is called consistent if the bitwise AND of all its elements is equal to the minimum value of the subarray.
#
# Return the number of consistent subarrays in nums.

class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        count = 0
        n = len(nums)

        for left in range(n):
            current_and = nums[left]
            current_min = nums[left]

            for right in range(left, n):
                current_and &= nums[right]
                current_min = min(current_min, nums[right])

                if current_and == current_min:
                    count += 1

        return count
