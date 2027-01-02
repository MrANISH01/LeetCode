class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        # maxele = max(nums)
        # n = len(nums)
        # for d in range(1,max(nums)+1):
        #     sum = 0
        #     for i in  range(0,n):
        #         sum += ceil(nums[i]/d)
        #     if(sum <=threshold):
        #         return d
        # return -1

        maxele = max(nums)
        n = len(nums)
        low = 1
        high = maxele
        if n > threshold:
            return -1
        while (low<=high):
            mid = (low+high)//2

            if(self.SumByD(nums,mid) <= threshold):
                high = mid - 1
            else:
                low = mid + 1
        return low
    def SumByD(self,nums,d):
        sum = 0
        n = len(nums)
        for i in range(n):
            sum += ceil(nums[i]/d)
        return sum


        