class Solution:
    def largestOddNumber(self, num: str) -> str:
        # Scan from the rightmost digit back to the beginning
        for i in range(len(num) - 1, -1, -1):
            if int(num[i]) % 2 == 1:
                return num[:i + 1]
                
        return ""