class Solution:
    def validPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        
        while left < right:
            if s[left] != s[right]:
                # Option 1: Skip s[left] -> check s[left + 1 ... right]
                # Option 2: Skip s[right] -> check s[left ... right - 1]
                skip_left = s[left + 1 : right + 1]
                skip_right = s[left : right]
                
                return skip_left == skip_left[::-1] or skip_right == skip_right[::-1]
            
            left += 1
            right -= 1
            
        return True