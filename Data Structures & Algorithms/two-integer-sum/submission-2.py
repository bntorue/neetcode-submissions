class Solution:
    '''
    U: both i and j add up to the target
        in: array (int), target(int)
        out: return indices
    P:
        1. dict = {}
        2. loop --> array
        3. compliment = target - nums[i] 
        4. is compliment in dict --> return [dict[compliment], i]
        5. add i into dict
        6. return -1

        [3,6,7,5,2] -->target = 11


    E: arry is not unique so repeating values, what if there is nothing to return
    '''
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        search_dict = {}

        for i in range(len(nums)):
            compliment = target - nums[i]
            curr_val = nums[i]

            if curr_val in search_dict:
                return [search_dict[curr_val], i]
            
            search_dict[compliment] = i
        
        return []












        