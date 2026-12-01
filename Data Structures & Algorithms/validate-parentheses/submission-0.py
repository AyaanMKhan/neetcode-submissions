class Solution:
    def isValid(self, s: str) -> bool:
        
        closeToChar = {"]" : "[", ")" : "(", "}" : "{"}
        stack = []


        for char in s:
            if char in closeToChar:
                if stack and stack[-1] == closeToChar[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        

        return True if stack == [] else False