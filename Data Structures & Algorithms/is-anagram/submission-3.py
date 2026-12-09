
# from collections import defaultdict

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         # we can use hashmap
#         # do comparison after the fact...
#         l =defaultdict(int)
#         r = defaultdict(int)
#         for char in s:
#             l[char]+=1
#         for char in t:
#             r[char]+=1
        
#         return l == r

#         # we couldve simply used the +1 left -1 right with character array, this likely wouldve been faster... especially because we already  check length 

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l = [0]*26
        
        for char in s:
            l[ord(char) - ord('a')]+=1
        for char in t: 
            l[ord(char) - ord('a')]-=1
        
        return not any(l)

