import bisect

class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        # 1. Sort nums to greedily pick the smallest numbers first
        nums.sort()
        
        # 2. Build prefix sum array in-place
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
            
        # 3. For each query, binary search the maximum count of elements
        res = []
        for q in queries:
            count = bisect.bisect_right(nums, q)
            res.append(count)
            
        return res