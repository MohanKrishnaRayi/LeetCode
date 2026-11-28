class Solution:
    def canThreePartsEqualSum(self, arr: List[int]) -> bool:
        total_sum = sum(arr)
        
        # Total sum must be divisible by 3
        if total_sum % 3 != 0:
            return False
            
        target = total_sum // 3
        count = 0
        current_sum = 0
        
        for num in arr:
            current_sum += num
            # When we reach the target sum, record a part
            if current_sum == target:
                count += 1
                current_sum = 0
                
        # We need at least 3 parts (if count > 3, extra parts sum to 0 and can merge into the 3rd)
        return count >= 3