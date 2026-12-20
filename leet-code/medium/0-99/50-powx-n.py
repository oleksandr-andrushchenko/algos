# Implement pow(x, n), which calculates x raised to the power n (i.e., xn).

from decimal import Decimal, localcontext


class Solution:
    def myPow(self, x: float, n: int) -> float:
        with localcontext() as ctx:
            ctx.prec = 50

            x = Decimal.from_float(x)
            result = Decimal(1)

            if n < 0:
                x = 1 / x
                n = -n

            while n:
                if n & 1:
                    result *= x

                n >>= 1
                if n:
                    x *= x

            return float(result)
