class Solution(object):
    def isPalindrome(self, s):
        
        cleaned_string = ""

        for ch in s:
            if ch.isalnum():
                cleaned_string += ch.lower()
        return cleaned_string == cleaned_string[::-1]