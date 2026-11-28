class Solution:
    def balancedStringSplit(self, s: str) -> int:
        balance = 0
        count = 0
        
        for char in s:
            if char == 'R':
                balance += 1
            else:  # char == 'L'
                balance -= 1
                
            # Whenever balance hits 0, we've found a balanced substring
            if balance == 0:
                count += 1
                
        return count