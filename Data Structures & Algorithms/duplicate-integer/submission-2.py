class Solution:
    '''
    U: return true if there are duplicates else return false
    P:
        1. create a set
        2. compare the len of set with len of list
        3. == -> false, != true
    E:
     [1, 2, 3, 3]
     [1, 2, 3]

    '''
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_nums = set(nums)

        return len(set_nums) != len(nums)
        