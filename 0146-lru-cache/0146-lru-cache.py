class Node:
    def __init__(self,key=-1,val=-1,prev=None,next=None):
        self.key=key
        self.val=val
        self.prev=prev
        self.next=next
    
class LRUCache:

    def __init__(self, capacity: int):
        self.sz=capacity
        self.head=Node()
        self.tail=Node()
        self.head.next=self.tail
        self.tail.prev=self.head
        self.mp={}
        
    def get(self, key: int) -> int:
        if key not in self.mp:return -1
        node=self.mp[key]
        self.put(node.key,node.val)
        return node.val 
        

    def put(self, key: int, value: int) -> None:
        node=self.mp.get(key,Node(key,value))
        node.val=value
        self.delete(node)
        node.next=self.head.next
        node.prev=self.head
        self.head.next.prev=node
        self.head.next=node
        self.sz-=1
        self.mp[key]=node
        if self.sz<0:
            self.delete(self.tail.prev)
    
    def delete(self,node):
        if node.key not in self.mp:return
        node.prev.next=node.next
        node.next.prev=node.prev
        self.sz+=1
        del self.mp[node.key]
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)