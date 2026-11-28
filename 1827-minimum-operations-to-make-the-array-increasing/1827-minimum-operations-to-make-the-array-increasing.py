class Solution:
    def minOperations(self, nums: List[int]) -> int:
        operations = 0
        
        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                # Target value needed to make nums[i] strictly greater than nums[i - 1]
                target = nums[i - 1] + 1
                operations += target - nums[i]
                nums[i] = target  # Update nums[i] to the target value
                
        return operations