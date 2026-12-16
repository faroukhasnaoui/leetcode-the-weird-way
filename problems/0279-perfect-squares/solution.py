from math import isqrt


class Solution:
    def numSquares(self, n: int) -> int:
        def is_square(m):
            return isqrt(m) ** 2 == m

        if is_square(n):                    # 1 square
            return 1
        while n % 4 == 0:                   # x4 doubles every side: same answer
            n //= 4
        if n % 8 == 7:                      # Legendre (1797): exactly these need 4
            return 4
        for a in range(1, isqrt(n) + 1):    # 2 squares?
            if is_square(n - a * a):
                return 2
        return 3                            # Lagrange (1770): never more than 4
