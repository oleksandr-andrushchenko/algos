# Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the
# signed 32-bit integer range [-231, 231 - 1], then return 0.
#
# Assume the environment does not allow you to store 64-bit integers (signed or unsigned).

class Solution:
    def reverse(self, x: int) -> int:
        result = 0

        while x:
            # Extract a digit while preserving its sign.
            digit = x % 10 if x > 0 else x % -10
            x = (x - digit) // 10

            # Check for overflow before appending the digit.
            if result > 214748364 or (
                    result == 214748364 and digit > 7
            ):
                return 0

            if result < -214748364 or (
                    result == -214748364 and digit < -8
            ):
                return 0

            result = result * 10 + digit

        return result
