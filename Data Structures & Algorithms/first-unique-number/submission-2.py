class FirstUnique:

    def __init__(self, nums: List[int]):
        self.q = deque(nums)
        self.unique = {}

        for n in nums:
            self.add(n)        

    def showFirstUnique(self) -> int:
        while self.q and not self.unique[self.q[0]]:
            self.q.popleft()
        
        if self.q:
            return self.q[0]
        
        return -1

    def add(self, value: int) -> None:
        if value not in self.unique:
            self.unique[value] = True
            self.q.append(value)
        else:
            self.unique[value] = False


# Your FirstUnique object will be instantiated and called as such:
# obj = FirstUnique(nums)
# param_1 = obj.showFirstUnique()
# obj.add(value)
