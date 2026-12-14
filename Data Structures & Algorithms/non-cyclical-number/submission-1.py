class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n != 1:
            if n in seen:
                return False
            seen.add(n)

            new_sum = 0
            while True:
                mod = n % 10
                new_sum += mod * mod
                n //= 10
                if n == 0:
                    break
            n = new_sum

        return True
