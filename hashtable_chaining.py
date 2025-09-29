# hashtable_chaining.py
# Hash table implementation using chaining with dynamic resizing

from typing import Any, List, Optional, Tuple
import random


class HashTable:
    def __init__(self, initial_capacity: int = 8):
        self.capacity = max(8, initial_capacity)
        self.size = 0
        self.buckets: List[List[Tuple[int, Any]]] = [[] for _ in range(self.capacity)]
        # Choose a prime for universal-style hashing
        self._prime = 2 ** 31 - 1
        self._a = random.randrange(1, self._prime)
        self._b = random.randrange(0, self._prime)

    def _hash(self, key: int) -> int:
        h = hash(key)
        return ((self._a * (h % self._prime) + self._b) % self._prime) % self.capacity

    def _load_factor(self) -> float:
        return self.size / float(self.capacity)

    def _rehash(self, new_capacity: int) -> None:
        old_items: List[Tuple[int, Any]] = []
        for bucket in self.buckets:
            for (k, v) in bucket:
                old_items.append((k, v))
        self.capacity = max(8, new_capacity)
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        self._a = random.randrange(1, self._prime)
        self._b = random.randrange(0, self._prime)
        for (k, v) in old_items:
            self.insert(k, v)

    def insert(self, key: int, value: Any) -> None:
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.size += 1
        if self._load_factor() > 0.75:
            self._rehash(self.capacity * 2)

    def search(self, key: int) -> Optional[Any]:
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for (k, v) in bucket:
            if k == key:
                return v
        return None

    def delete(self, key: int) -> bool:
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                if self.capacity > 8 and self._load_factor() < 0.2:
                    self._rehash(max(8, self.capacity // 2))
                return True
        return False

    def __len__(self) -> int:
        return self.size
