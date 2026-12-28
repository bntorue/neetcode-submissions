class Solution:
    '''
    k=1,k=2,k=3
    [1,2,3] --> 3
    U:
        in: array(nums) k(int)
        out: return the most fequent element in the array
    P:
        1. create a dict
        2. map the freq of every element
        3. put the values in sorted order in a list
        4. loop through values
        5. if len(values) == k --> return the values
        6. if len(values) > k --> remove the least element
        7. return the list 
    E: more elements in the array than k. 
    Q: What does k do in this poroblem? --> is k how many elements to return
    '''
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq_map = {}

        for num in nums:
            if num not in freq_map:
                freq_map[num] = 1
            else:
                freq_map[num] += 1
        
        top_freq_k = list(sorted(freq_map, key=freq_map.get))
        n = len(top_freq_k)

        for _ in range(n):
            if len(top_freq_k) == k:                
                return top_freq_k
            else:
                del top_freq_k[0]
        
        return []






        