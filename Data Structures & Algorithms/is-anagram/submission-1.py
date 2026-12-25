class Solution:
    '''
    U: you have two strgs and you want to determine if they are anagrams of each other
    P:
        1. if the lens are not equal != return false
        2. put all strs to lowercase
        3. sort both strgs 
        4. s == t --> return True else return False
    E: case sensitive
    '''
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        new_s = sorted(s.lower())
        new_t = sorted(t.lower())

        return new_s == new_t

        