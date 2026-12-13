# The count-and-say sequence is a sequence of digit strings defined by the recursive formula:
#
# countAndSay(1) = "1"
# countAndSay(n) is the run-length encoding of countAndSay(n - 1).
# Run-length encoding (RLE) is a string compression method that works by replacing each maximal group of consecutive
# identical characters with the concatenation of the length of the group followed by the character itself. For example,
# to compress the string "3322251" we replace "33" with "23", replace "222" with "32", replace "5" with "15", and
# replace "1" with "11". Thus the compressed string becomes "23321511".
#
# Given a positive integer n, return the nth element of the count-and-say sequence.

class Solution:
    def countAndSay(self, n: int) -> str:
        sequence = "1"

        for _ in range(n - 1):
            parts = []
            i = 0

            while i < len(sequence):
                j = i + 1

                while j < len(sequence) and sequence[j] == sequence[i]:
                    j += 1

                parts.append(str(j - i))
                parts.append(sequence[i])
                i = j

            sequence = "".join(parts)

        return sequence
