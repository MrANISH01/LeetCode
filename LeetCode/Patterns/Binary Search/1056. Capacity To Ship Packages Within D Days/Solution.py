class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        n =len(weights)
        low = max(weights)
        high = sum(weights)
        ans = 0
        while low <= high:
            mid = (low+high)//2

            least_capacity = self.canship(weights,days,mid)

            if least_capacity:
                ans = mid
                high = mid -1
                continue

            else:
                low = mid + 1
                continue
        return ans



            




    def canship(self,weights,days,capacity):
        n = len(weights)
        days_needed = 1
        current_load = 0
        for i in range(n):
            if current_load  + weights[i]> capacity:
                days_needed += 1
                current_load = 0
            current_load += weights[i]
        return days_needed <= days

            
        