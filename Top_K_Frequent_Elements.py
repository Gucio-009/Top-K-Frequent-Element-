from typing import List
from hashMap import HashMap

def script(nums: List[int], k: int) -> List[int]:
    count = HashMap()
    freq = [[] for i in range(len(nums) +1)]
    for i in nums:
        temp = count.get(i, 0)
        count.put(i, temp + 1)
        
    for num, cnt in count.items():
        freq[cnt].append(num)

    output = []

    for i in range(len(freq) - 1, 0, -1):
        for num in freq[i]:
            output.append(num)
            if(len(output) == k):
                return output
    