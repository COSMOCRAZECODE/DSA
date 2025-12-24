class HashMap:
    def __init__(self, size=1000):
        self.size = size
        self.map = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.map[idx]):
            if k == key:
                self.map[idx][i] = (key, value)
                return
        self.map[idx].append((key, value))

    def get(self, key):
        idx = self._hash(key)
        for k, v in self.map[idx]:
            if k == key:
                return v
        return -1

    def remove(self, key):
        idx = self._hash(key)
        self.map[idx] = [(k, v) for k, v in self.map[idx] if k != key]


h = HashMap()
h.put("S1", "Raj")
h.put("S2", "Pretty")
h.put("S3", "Uma")
h.put("S4", "Raashi")

print(h.get("S1"))
print(h.get("S4"))
print(h.get("s"))

h.remove("S3")