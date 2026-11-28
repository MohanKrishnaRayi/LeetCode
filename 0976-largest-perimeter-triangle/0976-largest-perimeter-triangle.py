class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        # Sort in ascending order
        nums.sort()
        
        # Iterate backwards starting from the largest triplet
        for i in range(len(nums) - 1, 1, -1):
            if nums[i - 2] + nums[i - 1] > nums[i]:
                return nums[i - 2] + nums[i - 1] + nums[i]
                
        return 0