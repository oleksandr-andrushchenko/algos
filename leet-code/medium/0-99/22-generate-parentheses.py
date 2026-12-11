# Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []
        path = []

        def backtrack(opened: int, closed: int) -> None:
            if closed == n:
                result.append("".join(path))
                return

            if opened < n:
                path.append("(")
                backtrack(opened + 1, closed)
                path.pop()

            if closed < opened:
                path.append(")")
                backtrack(opened, closed + 1)
                path.pop()

        backtrack(0, 0)
        return result
