class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        # Approach : run both parallelly!!!
        # parallel pointers using a while loop
        # Testcase : g = [10,9,8,7] and s = [5,6,7,8]

        i = j = 0
        res = 0
        print(g)
        print(s)
        while(i<len(g) and j<len(s)):
            if g[i]<=s[j]:
                i+=1
                res+=1
            j+=1
        return res
