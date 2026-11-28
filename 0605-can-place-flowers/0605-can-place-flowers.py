class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True
            
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                # Check if left boundary/neighbor is empty
                empty_left = (i == 0) or (flowerbed[i - 1] == 0)
                
                # Check if right boundary/neighbor is empty
                empty_right = (i == len(flowerbed) - 1) or (flowerbed[i + 1] == 0)
                
                # If both adjacent spots are empty, plant a flower here
                if empty_left and empty_right:
                    flowerbed[i] = 1
                    n -= 1
                    if n == 0:
                        return True
                        
        return n <= 0