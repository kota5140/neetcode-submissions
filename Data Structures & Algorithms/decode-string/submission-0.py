class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        k = []
        for c in s:
            if c == "[":
                stack.append(("".join(k)))
                k = []
            elif c == "]":
                encoded_string = []
                while True:
                    a = stack.pop()
                    if a.isnumeric():
                        break
                    encoded_string.append(a)
                stack.append("".join(encoded_string[::-1])*int(a))
            elif c.isnumeric():
                k.append(c)
            else:
                stack.append(c)
        return "".join(stack)