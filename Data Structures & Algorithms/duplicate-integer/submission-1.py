'''
U: Find out if their are any duplicates in an array
     in:[nums]
     out: T/F --> bool
P: 
   1. create a set with the input
   2. compare the length of the set with the length of the input
   3. if the set is less than the input: return true
   4. else just return false
E: empty string what should we return 
'''

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_nums = set(nums)

        if len(set_nums) < len(nums):
            return True
        
        return False
        