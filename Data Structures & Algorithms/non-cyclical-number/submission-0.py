class Solution:
    def isHappy(self, n: int) -> bool:
        sum = n
        nums = set()

        while sum != 1:
            if sum in nums:
                return False
            nums.add(sum)

            new_sum = 0
            while True:
                mod = sum % 10
                new_sum += mod * mod
                sum //= 10
                if sum == 0:
                    break
            sum = new_sum

        return True
