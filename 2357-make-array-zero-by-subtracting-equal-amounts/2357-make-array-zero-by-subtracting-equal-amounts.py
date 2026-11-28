class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        # Count unique positive numbers using a set
        return len(set(x for x in nums if x > 0))