class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        current_str = ""
        curr_num = 0
        for c in s:
            if c == "[":
                stack.append((current_str, curr_num))
                current_str = ""
                curr_num = 0
            elif c == "]":
                prev_str, prev_num = stack.pop()
                current_str = prev_str + current_str * prev_num
            elif c.isdigit():
                curr_num = 10 * curr_num + int(c)
            else:
                current_str += c
        return current_str