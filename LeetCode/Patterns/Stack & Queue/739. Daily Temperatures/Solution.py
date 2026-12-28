class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        # n = len(temperatures)
        # res=[]
        # for i in range(n):
        #     fin=0
        #     for j in range(i+1,n):
        #         if(temperatures[i]<temperatures[j]):
        #             fin = j-i
        #             break
        #     res.append(fin)
        # return res

        n = len(temperatures)
        res=[0]*n
        stack=[]
        for i in range(n):
            currTemp = temperatures[i]
            while(stack):
                idx = stack[-1]
                temptop = temperatures[idx]

                if(temptop < currTemp):
                    res[idx]=i-idx
                    stack.pop()
                else:
                    break
            stack.append(i)
        return res







            

                

                    
                

        