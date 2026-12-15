class Solution:
    def possible(self,bloomDay,day,m,k):
        n = len(bloomDay)
        cnt = 0
        noofB = 0
        for i in range(0,n):
            if(bloomDay[i]<=day):
                cnt+=1
            else:
                noofB += (cnt//k)
                cnt = 0
        noofB =(noofB + (cnt//k))
        if(noofB >= m ):
            return True
        else:
            return False


    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n=len(bloomDay)
        low = min(bloomDay)
        high = max(bloomDay)
        ans = -1
        if n < m*k:
            return ans
        while (low<=high):
            mid = (low+high)//2
            if self.possible(bloomDay,mid,m,k)==True:
                ans = mid
                high = mid -1
            else:
                low = mid + 1
        return ans



        