from typing import List, Tuple
from nodeList import NodeList 

class HashMap:

    def __init__(self):
        self.map = [NodeList(-1, -1) for i in range(1000)]

    def hash(self, key):
        return key % len(self.map)

    def put(self, key: int, value: int) -> None:
        self.map[self.hash(key)].put(key, value)

    def get(self, key: int, val: int = None) -> int:
        return self.map[self.hash(key)].get(key, val)
    
    def remove(self, key: int) -> None:
        self.map[self.hash(key)].remove(key)
            
    def contains(self, key: int) -> bool:
        return self.map[self.hash(key)].contains(key)
    
    def values(self) -> List[int]:
        result = []
        for nodes in self.map:
            result.extend(nodes.values())
        return result
    
    def items(self) -> List[Tuple[int, int]]:
        result = []
        for nodes in self.map:
            result.extend(nodes.items())
        return result
    
    def sum(self) -> int:
        result = 0
        for nodes in self.map:
            result += nodes.sum()
        return result

