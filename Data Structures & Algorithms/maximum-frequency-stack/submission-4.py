from collections import defaultdict
class FreqStack:

    def __init__(self):
        self.count = defaultdict(int)
        self.stack = [[] for _ in range(20000)]
        self.sp = 0

    def push(self, val: int) -> None:
        self.count[val] += 1
        if not self.stack[self.count[val]]:
            self.sp += 1
        self.stack[self.count[val]].append(val)

    def pop(self) -> int:
        val = self.stack[self.sp].pop()
        self.count[val] -= 1
        if not self.stack[self.sp]:
            self.sp -= 1
        return val
            


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()