class Solution:
    def isBalanced(self, s: str) -> bool:
        # code here
        b = []
        for c in s:
            match c:
                case '{':
                    b.append(c)
                case '}':
                    if len(b) == 0:
                        return False
                    if b[-1] != '{':
                        return False
                    b.pop()
                case '[':
                    b.append(c)
                case ']':
                    if len(b) == 0:
                        return False
                    if b[-1] != '[':
                        return False
                    b.pop()
                case '(':
                    b.append(c)
                case ')':
                    if len(b) == 0:
                        return False
                    if b[-1] != '(':
                        return False
                    b.pop()
        if len(b) > 0:
            return False
        return True