class Solution:
    def replaceDigits(self, s: str) -> str:
        l=""
        v=0
        for ch in s:
            if ch.isalpha():
                l+=ch
                v=ord(ch)
            else:
                l+=str(chr(v+int(ch)))
        return l

        