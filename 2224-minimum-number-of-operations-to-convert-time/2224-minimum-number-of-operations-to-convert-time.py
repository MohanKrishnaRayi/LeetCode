class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        # Convert "HH:MM" strings into total minutes
        curr_min = int(current[:2]) * 60 + int(current[3:])
        corr_min = int(correct[:2]) * 60 + int(correct[3:])
        
        diff = corr_min - curr_min
        ops = 0
        
        # Greedily take the largest available operation steps
        for step in [60, 15, 5, 1]:
            ops += diff // step
            diff %= step
            
        return ops