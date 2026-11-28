class Solution:
    def minNumberOfHours(self, initialEnergy: int, initialExperience: int, energy: List[int], experience: List[int]) -> int:
        training_hours = 0
        
        # 1. Calculate required training hours for energy
        total_energy_needed = sum(energy) + 1
        if initialEnergy < total_energy_needed:
            training_hours += total_energy_needed - initialEnergy
            
        # 2. Simulate fights and calculate required training hours for experience
        curr_exp = initialExperience
        for exp in experience:
            if curr_exp <= exp:
                needed = exp - curr_exp + 1
                training_hours += needed
                curr_exp += needed
            curr_exp += exp
            
        return training_hours