class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for idx in range(len(digits) - 1, -1, -1):
            digits[idx] += 1
            if digits[idx] < 10:
                return digits
            else:
                digits[idx] %= 10
            
        digits.insert(0, 1)
        return digits




        