class Solution:
    from math import ceil,floor
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for t in tokens:
            if t in '+-*/':
                b,a=stack.pop(),stack.pop()

                if t =='+':
                    stack.append(b+a)

                elif  t =='-':
                    stack.append(a-b)

                elif  t =='*':
                    stack.append(b*a)
                
                else:
                    division=a/b
                    if division<0:

                        stack.append(self.ceil(division))
                    else:
                        stack.append(self.floor(division))
            
            else:
                stack.append(int(t))
        return stack[0]
                