class NumArray:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.nums = nums[:]          # keep current values so update() can compute a delta
        self.fen = [0] * (self.n + 1)
        for i in range(self.n):
            self._add(i + 1, nums[i])

    def _add(self, i: int, delta: int) -> None:
        while i <= self.n:
            self.fen[i] += delta
            i += i & -i

    def update(self, index: int, val: int) -> None:
        delta = val - self.nums[index]
        self.nums[index] = val
        self._add(index + 1, delta)     # convert to 1-based here

    def _prefix_sum(self, i: int) -> int:
        s = 0
        while i > 0:
            s += self.fen[i]
            i -= i & -i
        return s

    def sumRange(self, left: int, right: int) -> int:
        return self._prefix_sum(right + 1) - self._prefix_sum(left)