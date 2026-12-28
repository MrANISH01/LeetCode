class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack1=[]
        stack=[]

        for ch in s:
            if ch=='#':
                if stack1:
                    stack1.pop()
            else:
                stack1.append(ch)

        for char in t:
            if char=='#':
                if stack:
                    stack.pop()
            else:
                stack.append(char)
        return((stack1==stack))

        
