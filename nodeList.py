from typing import List, Tuple

class NodeList:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        
    def put(self, key: int, value: int) -> None:
        cur = self
        
        while cur.next:
            if cur.next.key == key:
                cur.next.val = value
                return
            cur = cur.next
        
        cur.next = NodeList(key, value)
        
    def remove(self, key: int) -> None:
        cur = self
        
        while cur and cur.next:
            if cur.next.key == key:
                cur.next = cur.next.next
                return
            cur = cur.next
            
    def get(self, key: int, val: int = None) -> int:
        cur = self
        
        while cur.next:
            if cur.next.key == key:
                return cur.next.val
            cur = cur.next
            
        if val is not None:
            return val
        
        raise KeyError(f"Key {key} not found")
        
    
    def count(self) -> int:
        cur = self
        n = 0
        while cur.next:
            n+=1
            cur = cur.next
        return n
    
    def sum(self) -> int:
        cur = self
        n = 0
        while cur.next:
            n+=cur.next.val
            cur = cur.next
        return n
            
    def contains(self, key: int) -> bool:
        cur = self
         
        while cur.next:
            if cur.next.key == key:
                return True
            cur = cur.next
        return False
    
    def values(self) -> List[int]:
        values = []
        cur = self
        while cur.next:
            values.append(cur.next.val)
            cur = cur.next
        return values
      
    def items(self) -> List[Tuple[int, int]]:
        cur = self
        results =[]
        
        while cur.next:
            results.append((cur.next.key, cur.next.val))
            cur = cur.next
            
        return results