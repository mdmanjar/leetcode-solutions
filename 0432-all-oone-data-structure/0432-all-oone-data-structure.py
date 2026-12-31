import heapq
from collections import defaultdict


class Node:
    def __init__(self, key="", count=0):
        self.key = key
        self.count = count
        self.prev = None
        self.next = None


class DLL:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.sz = 0

    def append(self, node: Node) -> None:
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
        self.sz += 1

    def delete(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = None
        self.sz -= 1

    def __len__(self) -> int:
        return self.sz

    def peek_key(self) -> str:
        return "" if self.sz == 0 else self.head.next.key


class AllOne:
    def __init__(self):
        self.mp: dict[str, Node] = {}
        self.buckets: dict[int, DLL] = defaultdict(DLL)
        self.min_hp: list[int] = []
        self.max_hp: list[int] = []  # store -count for max

    def _push_count(self, c: int) -> None:
        heapq.heappush(self.min_hp, c)
        heapq.heappush(self.max_hp, -c)

    def _move(self, node: Node, old_c: int, new_c: int) -> None:
        if old_c > 0:
            self.buckets[old_c].delete(node)
            if len(self.buckets[old_c]) == 0:
                del self.buckets[old_c]
        if new_c > 0:
            node.count = new_c
            self.buckets[new_c].append(node)
            self._push_count(new_c)
        else:
            del self.mp[node.key]

    def inc(self, key: str) -> None:
        if key not in self.mp:
            n = Node(key, 1)
            self.mp[key] = n
            self._move(n, 0, 1)
        else:
            n = self.mp[key]
            self._move(n, n.count, n.count + 1)

    def dec(self, key: str) -> None:
        if key not in self.mp:
            return
        n = self.mp[key]
        self._move(n, n.count, n.count - 1)

    def getMaxKey(self) -> str:
        while self.max_hp:
            c = -self.max_hp[0]
            if c in self.buckets and len(self.buckets[c]) > 0:
                return self.buckets[c].peek_key()
            heapq.heappop(self.max_hp)
        return ""

    def getMinKey(self) -> str:
        while self.min_hp:
            c = self.min_hp[0]
            if c in self.buckets and len(self.buckets[c]) > 0:
                return self.buckets[c].peek_key()
            heapq.heappop(self.min_hp)
        return ""
        


# Your AllOne object will be instantiated and called as such:
# obj = AllOne()
# obj.inc(key)
# obj.dec(key)
# param_3 = obj.getMaxKey()
# param_4 = obj.getMinKey()