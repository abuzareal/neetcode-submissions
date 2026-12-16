class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        i, j = 0, len(people) - 1
        people.sort()
        boats = 0

        while i <= j:
            if people[i] + people[j] <= limit:
                boats += 1
                i += 1
                j -= 1
            else:
                j -= 1
                boats += 1
        
        return boats