from collections import Counter

class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        counts = Counter(s)
        length = 0
        has_odd = False
        
        for count in counts.values():
            if count % 2 == 0:
                length += count
            else:
                length += count - 1  # Add the even part of the odd count
                has_odd = True       # Mark that we have at least one odd character left
                
        # If there was any character with an odd count, we can place 1 character in the center
        if has_odd:
            length += 1
            
        return length