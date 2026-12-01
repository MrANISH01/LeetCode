class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        res=""
        a=0
        b=0
        for ch in num1:
            digit = ord(ch)-ord('0')
            a = a*10+digit
        
        for ch in num2:
            digit = ord(ch)-ord('0')
            b = b*10+digit
        print(a)
        print(b)


        c=a+b
        print(c)
        
        return str(c)


            


        