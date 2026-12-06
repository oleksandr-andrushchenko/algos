# You are given an integer array nums of length n and an integer target.
#
# Find three integers at distinct indices in nums such that the sum is closest to target.
#
# Return the sum of the three integers.
#
# You may assume that each input would have exactly one solution.

class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums = sorted(nums)
        n = len(nums)
        closest = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            left, right = i + 1, n - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == target:
                    return total

                if abs(total - target) < abs(closest - target):
                    closest = total

                if total < target:
                    left += 1
                else:
                    right -= 1

        return closest
