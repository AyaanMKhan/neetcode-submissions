class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []

        for n in num:
            while stack and k and n < stack[-1]:
                stack.pop()
                k -= 1
            stack.append(n)
        
        if k > 0:
            stack = stack[:-k]
            
        i = 0
        while i < len(stack) and stack[i] == "0":
            i += 1
        stack = stack[i:]

        res = "".join(stack)
        return res if res else "0"