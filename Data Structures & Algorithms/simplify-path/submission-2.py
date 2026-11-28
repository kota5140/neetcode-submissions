class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        buf = []
        for c in path:
            print(stack, buf)
            if c == "/":
                if buf:
                    if buf == [".","."]:
                        if stack:
                            stack.pop()
                    elif buf != ["."]:
                        stack.append("".join(buf))
                    buf = []
            else:
                buf.append(c)
        if buf:
            if buf == [".","."]:
                if stack:
                    stack.pop()
            elif buf != ["."]:
                stack.append("".join(buf))
            buf = []
        if not stack:
            return "/"
        return "/"+"/".join(stack)