class Solution:
    def maximumTime(self, time: str) -> str:
        t = list(time)
        
        # Handle index 0 (First hour digit)
        if t[0] == '?':
            t[0] = '2' if t[1] in ['?', '0', '1', '2', '3'] else '1'
            
        # Handle index 1 (Second hour digit)
        if t[1] == '?':
            t[1] = '3' if t[0] == '2' else '9'
            
        # Handle index 3 (First minute digit)
        if t[3] == '?':
            t[3] = '5'
            
        # Handle index 4 (Second minute digit)
        if t[4] == '?':
            t[4] = '9'
            
        return "".join(t)