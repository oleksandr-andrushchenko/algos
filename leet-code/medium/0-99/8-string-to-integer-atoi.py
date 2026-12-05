# Implement the myAtoi(string s) function, which converts a string to a 32-bit signed integer.
#
# The algorithm for myAtoi(string s) is as follows:
#
# Whitespace: Ignore any leading whitespace (" ").
# Signedness: Determine the sign by checking if the next character is '-' or '+', assuming positivity if neither present.
# Conversion: Read the integer by skipping leading zeros until a non-digit character is encountered or the end of the
# string is reached. If no digits were read, then the result is 0.
# Rounding: If the integer is out of the 32-bit signed integer range [-231, 231 - 1], then round the integer to remain
# in the range. Specifically, integers less than -231 should be rounded to -231, and integers greater than 231 - 1
# should be rounded to 231 - 1.
# Return the integer as the final result.
#
# Note:​​​​​​​ You must not use any built-in library function that converts a string to a number
# (for example, atoi, stoi, Integer.parseInt, int(), parseInt, Number()). Perform the conversion manually.

class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)

        # Skip leading spaces.
        while i < n and s[i] == " ":
            i += 1

        # Read an optional sign.
        sign = 1
        if i < n and s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1

        value = 0
        limit = 2147483647 if sign == 1 else 2147483648

        # Convert ASCII digits manually.
        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")

            if value > (limit - digit) // 10:
                return sign * limit

            value = value * 10 + digit
            i += 1

        return sign * value
