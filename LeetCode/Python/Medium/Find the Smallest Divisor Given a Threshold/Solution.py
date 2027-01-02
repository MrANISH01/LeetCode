class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        maxele = max(nums)
        n = len(nums)
        for d in range(1,max(nums)+1):
            sum = 0
            for i in  range(0,n):
                sum += ceil(nums[i]/d)
            if(sum <=threshold):
                return d
        return -1

        