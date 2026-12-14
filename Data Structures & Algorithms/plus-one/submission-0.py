class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        addOn = 1

        for idx in range(len(digits) - 1, -1, -1):
            if addOn == 0:
                break
            digits[idx] += addOn
            addOn = digits[idx] // 10
            digits[idx] %= 10
            
        if addOn > 0:
            digits.insert(0, addOn)

        return digits




        