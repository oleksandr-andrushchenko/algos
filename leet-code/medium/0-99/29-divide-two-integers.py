# Given two integers dividend and divisor, divide two integers without using multiplication, division, and mod operator.
#
# The integer division should truncate toward zero, which means losing its fractional part. For example, 8.345 would be
# truncated to 8, and -2.7335 would be truncated to -2.
#
# Return the quotient after dividing dividend by divisor.
#
# Note: Assume we are dealing with an environment that could only store integers within the 32-bit signed integer
# range: [−231, 231 − 1]. For this problem, if the quotient is strictly greater than 231 - 1, then return 231 - 1, and
# if the quotient is strictly less than -231, then return -231.

class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if divisor == 0:
            raise ZeroDivisionError("division by zero")

        if dividend == -2147483648 and divisor == -1:
            return 2147483647

        negative = (dividend < 0) != (divisor < 0)

        # Keep both values negative to safely handle -2^31.
        remaining = -dividend if dividend > 0 else dividend
        value = -divisor if divisor > 0 else divisor
        multiple = -1

        # Find the largest usable doubled divisor without overflow.
        while value >= -1073741824 and remaining <= value + value:
            value += value
            multiple += multiple

        quotient = 0

        while True:
            if remaining <= value:
                remaining -= value
                quotient += multiple

            if multiple == -1:
                break

            value >>= 1
            multiple >>= 1

        return quotient if negative else -quotient
