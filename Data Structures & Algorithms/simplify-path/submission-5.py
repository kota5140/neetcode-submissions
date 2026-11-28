class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        slashless_path = path.split("/")
        for st in slashless_path:
            if st == "..":
                if stack:
                    stack.pop()
            elif st == "." or st == "":
                continue
            else:
                stack.append(st)
        return "/"+"/".join(stack)