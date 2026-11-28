class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        tokens = path.split("/")
        for st in tokens:
            if st == "..":
                if stack:
                    stack.pop()
            elif st == "." or st == "":
                continue
            else:
                stack.append(st)
        return "/"+"/".join(stack)