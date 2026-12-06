class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        n = len(piles)
        low = 1
        high = max(piles)
        while(low <= high):
            mid = (low+high)//2

            totaltime = self.time_req(piles,mid)

            if totaltime <= h:
                high = mid -1
            else:
                low = mid + 1
        return low

           
            


    def time_req(self,arr,hourly):
        n = len(arr)
        totalhrs = 0
        for i in range(n):
            totalhrs += math.ceil(arr[i]/hourly)
        return totalhrs
        