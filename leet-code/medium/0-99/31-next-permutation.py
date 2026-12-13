# A permutation of an array of integers is an arrangement of its members into a sequence or linear order.
#
# For example, for arr = [1, 2, 3], the following are all the permutations of arr: [1, 2, 3], [1, 3, 2], [2, 1, 3],
# [2, 3, 1], [3, 1, 2], [3, 2, 1].
# The next permutation of an array of integers is the next lexicographically greater permutation of its integer. More
# formally, if all the permutations of the array are sorted in one container according to their lexicographical order,
# then the next permutation of that array is the permutation that follows it in the sorted container. If such
# arrangement is not possible, the array must be rearranged as the lowest possible order (i.e., sorted in ascending order).

class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        # Find the rightmost position that can be increased.
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            # Find the smallest larger value in the descending suffix.
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1

            nums[i], nums[j] = nums[j], nums[i]

        # Reverse the suffix into ascending order.
        left, right = i + 1, len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
