class Solution:
    '''
    U: group anagrams together and return them in any order
        in: array(strs)
        out: sublist(anagrams)
    P:
      1. create a dict
      2. loop through strs
      3. sort the word map to a key
      4. if key not in dict: create a empty list as the data type for values in a key
      5. append the word assoicauted with that key
      6. return list(group_anagrams[key].values())
    E:
    '''
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_anagrams = {}

        for wrd in strs:
            key = "".join(sorted(wrd))

            if key not in group_anagrams:
                group_anagrams[key] = []
            
            group_anagrams[key].append(wrd)
        

        return list(group_anagrams.values())
        