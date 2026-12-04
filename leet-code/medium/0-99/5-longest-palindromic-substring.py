# Given a string s, return the longest palindromic substring in s.

class Solution:
    def longestPalindrome(self, s: str) -> str:
        start = 0
        max_length = 0
        n = len(s)

        for center in range(n):
            for left, right in ((center, center), (center, center + 1)):
                while left >= 0 and right < n and s[left] == s[right]:
                    length = right - left + 1

                    if length > max_length:
                        start = left
                        max_length = length

                    left -= 1
                    right += 1

        return s[start:start + max_length]
