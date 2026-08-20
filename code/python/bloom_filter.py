class BloomFilter:
    def __init__(self, size=10000, hashes=4):
        self.size = size
        self.hashes = hashes
        self.bits = [0] * size

    def _positions(self, value):
        for i in range(self.hashes):
            yield hash((i, value)) % self.size

    def add(self, value):
        for p in self._positions(value):
            self.bits[p] = 1

    def might_contain(self, value):
        return all(
            self.bits[p] == 1
            for p in self._positions(value)
        )
