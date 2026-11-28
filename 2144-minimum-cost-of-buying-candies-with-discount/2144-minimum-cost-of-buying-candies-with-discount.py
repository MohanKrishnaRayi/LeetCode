class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        # Sort costs in descending order
        cost.sort(reverse=True)
        
        total_cost = 0
        
        # Add the cost of candies, skipping every 3rd candy (index % 3 == 2)
        for i in range(len(cost)):
            if i % 3 != 2:
                total_cost += cost[i]
                
        return total_cost