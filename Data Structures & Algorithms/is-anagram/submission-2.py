class Solution:
    '''
    U: Return true if two strs are anagrams of each other else return False
    P:
        1. sort both strings
        2. compare them both --> return True or False
    E:
    '''
    def isAnagram(self, s: str, t: str) -> bool:
        s_sort, t_sort = sorted(s), sorted(t)

        return s_sort == t_sort
        