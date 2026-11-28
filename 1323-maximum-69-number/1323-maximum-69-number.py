class Solution:
    def maximum69Number (self, num: int) -> int:
        # Convert integer to string to replace the first '6' with '9'
        return int(str(num).replace('6', '9', 1))