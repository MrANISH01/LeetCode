class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack1=[]
        stack=[]

        for ch in s:
            if stach=='#':
                stack1.pop()
            else:
                stack1.append(ch)

        for char in t:
            if char=='#':
                stack.pop()
            else:
                stack.append(char)
        return((stack1==stack))

        
