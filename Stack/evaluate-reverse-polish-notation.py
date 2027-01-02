class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        operator={'+','-','*','/'}
        for i in tokens:
            stack.append(i)
            if(i in operator):
                op=stack.pop()
                val2=int(stack.pop())
                val1=int(stack.pop())
                if(op=='+'):
                    stack.append(val1+val2)
                elif(op=='-'):
                    stack.append(val1-val2)
                elif(op=='*'):
                    stack.append(val1*val2)
                else:
                    stack.append(int(val1/val2))
        print(stack)
        return int(stack[0])