class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        # Sort both arrays
        seats.sort()
        students.sort()
        
        # Sum up absolute differences between matched seats and students
        return sum(abs(seat - student) for seat, student in zip(seats, students))