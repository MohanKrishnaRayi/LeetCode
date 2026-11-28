class Solution:
    def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
        # Sort boxTypes descending by units per box (index 1)
        boxTypes.sort(key=lambda x: x[1], reverse=True)
        
        total_units = 0
        
        for num_boxes, units_per_box in boxTypes:
            # Take as many boxes of this type as possible
            boxes_to_take = min(truckSize, num_boxes)
            total_units += boxes_to_take * units_per_box
            truckSize -= boxes_to_take
            
            # If the truck is full, we can stop early
            if truckSize == 0:
                break
                
        return total_units