class Solution:
    def minimumSum(self, num: int) -> int:
        # Extract digits and sort them in ascending order
        digits = sorted(str(num))
        
        # d0 and d1 go to tens place, d2 and d3 go to ones place
        new1 = int(digits[0] + digits[2])
        new2 = int(digits[1] + digits[3])
        
        return new1 + new2