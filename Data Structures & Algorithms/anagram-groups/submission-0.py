class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
         hashmap = {}
         i = 0

         while i < len(strs):
            string = "".join(sorted(strs[i]))
            if string not in hashmap:
                hashmap[string] = [strs[i]]
            else:
                hashmap[string].append(strs[i])
            i += 1
         return list(hashmap.values())