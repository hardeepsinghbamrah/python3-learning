"""
Stage 14 — Hashing & Hash Tables
Run: python3 14_nonlinear_structures/01_hashing.py

Topics:
- A HASH FUNCTION turns a key into an integer index. A HASH TABLE uses that index
  to store/find a value in O(1) average time.
- Python's dict and set ARE hash tables — that's why key lookup is so fast.
- COLLISION = two keys hash to the same index. A common fix is "chaining": each
  bucket holds a list of (key, value) pairs.
- LOAD FACTOR = items / buckets. Too high -> more collisions -> slower.
- Only HASHABLE (immutable) things can be keys: str, int, tuple — not list/dict.
"""

# --- Examples ---

# Python's built-in hash() is the hash function dict/set use under the hood.
print(hash("apple"))          # some large int (changes per run for strings)
print(hash(42))               # 42

# dict lookup is O(1) average vs scanning a list which is O(n).
phone = {"Ada": "111", "Bob": "222"}
print(phone["Ada"])           # direct jump to the bucket, no scanning

# A tiny hash table built by hand, using chaining for collisions.
class HashTable:
    def __init__(self, size=8):
        self.size = size
        self.buckets = [[] for _ in range(size)]   # each bucket is a list of [key, value]

    def _index(self, key):
        return hash(key) % self.size                # squeeze the hash into a bucket index

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:                         # update if the key already exists
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])                 # otherwise add a new pair

    def get(self, key):
        bucket = self.buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        raise KeyError(key)

ht = HashTable()
ht.put("name", "Ada")
ht.put("lang", "Python")
print(ht.get("name"), ht.get("lang"))   # Ada Python


# --- TODO 1 ---
# Count word frequencies in a sentence using a dict:
#   "the cat sat on the mat" -> {"the": 2, "cat": 1, ...}
# Then do the same with collections.Counter and confirm they match.

# --- TODO 2 ---
# Add a contains(self, key) method to HashTable that returns True/False without
# raising. Add a delete(self, key) that removes a pair from its bucket.

# --- TODO 3 ---
# Two lists may share elements. Use a set to find the COMMON elements between
# [1, 2, 3, 4] and [3, 4, 5, 6] in O(n) — then explain why a set makes it fast.
