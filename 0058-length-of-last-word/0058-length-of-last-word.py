class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.strip()
        n=s.rfind(" ")
        if(n==-1):
            return len(s)
        else:
            return len(s[n+1:])