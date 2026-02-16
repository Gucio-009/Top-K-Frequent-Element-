from typing import List
from Top_K_Frequent_Elements import script

if __name__ == "__main__":
    correct = False
    print("\033[32mTop K Frequent Elements\033[0m")
    print("\033[32mConstraints:\033[0m")
    print("     \033[32m-1000 <= nums[i] <= 1000\033[0m")
    print("     \033[32m1 <= k <= number of distinct elements in nums\033[0m")
    
    while not correct:
        nums = [int(x) for x in input("\033[33mEnter the numbers that will be included in the list(split them with 'space'): \033[0m").split()]
        correct = True

        for num in nums:
            if -1000 <= num <= 1000:
                continue
            correct = False
     
    
    
    k = int(input("\033[33mEnter K value: \033[0m"))
    
    while 1 > k  or k > len(set(nums)):
        k = int(input("\033[31mInvalid k, eneter again: \033[0m"))
        
    
    print(script(nums, k))
    
        
    
    