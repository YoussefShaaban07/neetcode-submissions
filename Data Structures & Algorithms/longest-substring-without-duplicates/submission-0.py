class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen=[]
        i=0
        best=0
        while i < len(s):
            if s[i] in seen:
                seen=seen[seen.index(s[i])+1:]
            seen.append(s[i])
            best=max(best, len(seen))
            i+=1
        return best
            

        