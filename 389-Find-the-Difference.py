class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        xr = 0
        for i in s + t:
            xr ^= ord(i)
        return chr(xr)
        