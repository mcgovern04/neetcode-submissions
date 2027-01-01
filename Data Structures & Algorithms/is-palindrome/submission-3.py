class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = s.replace(" ", "")
        s = s.replace("?", "")
        s = s.replace("!", "")
        s = s.replace(".", "")
        s = s.replace(",", "")
        s = s.replace("'", "")
        s = s.replace(":", "")
        s = s.replace(";", "")
        s = s.replace("[", "")
        s = s.replace("]", "")
        s = s.lower()

        s_length = len(s)

        i = 0
        j = len(s) - 1
        is_palindrome = True

        while i < j:
            if s[i] != s[j]:
                is_palindrome = False
                break
            i += 1
            j -= 1

        return is_palindrome
