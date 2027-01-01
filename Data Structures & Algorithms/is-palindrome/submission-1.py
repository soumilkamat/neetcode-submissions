class Solution:
    def isAlphaNumeric(self, char: string):
        asciiVal = ord(char)
        if (asciiVal >= ord("A") and asciiVal <= ord("Z")) or (asciiVal >= ord("a") and asciiVal <= ord("z")) or (asciiVal >= ord("0") and asciiVal <= ord("9")):
            return True
        else:
            return False
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1

        while True:
            while ((i <= len(s)-1 )and not self.isAlphaNumeric(s[i])):
                i+=1
            while ((j>=0) and not self.isAlphaNumeric(s[j])):
                j-=1
            if i>=j:
                return True
            if s[i].lower() != s[j].lower():
                return False
            i+=1
            j-=1


