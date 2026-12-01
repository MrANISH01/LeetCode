class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        n = len(height)
        amt = 0
        l = 0
        r = n-1
        
        while l<r:
            width = r-l
            min_height = min(height[l],height[r])

            area = min_height  * width

            if area > amt:
                amt = area
            if(height[l]>height[r]):
                r -= 1
            else:

                l +=1
        return amt

                    



        