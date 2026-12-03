class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        # freq = {0:0}
        # for i in range(n):
        #     if nums[i] in freq:
        #         freq[nums[i]] += 1
        #     else:
        #         freq[nums[i]]=0
        # for i in range(n):
        #     if(freq[nums[i]]==0):
        #         return nums[i]
        if(n==1):
            return nums[0]
        if (nums[0]!=nums[1]):
            return nums[0]
        if(nums[n-1]!=nums[n-2]):
            return nums[n-1]

        left = 1
        right = n-2
        while(left <= right):
            mid = (left+right) // 2
            
            if(nums[mid]!= nums[mid+1] and nums[mid] != nums[mid-1]):
                return nums[mid]

            #hami left ma xum
            if(mid % 2 == 1 and nums[mid-1] == nums[mid]) or (mid % 2 == 0 and nums[mid] == nums[mid+1]):
                left = mid + 1
            else:
                #right ma xum
                right = mid -1

        return -1



        