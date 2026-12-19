class Solution(object):
    def isPalindrome(self, x):
        revised = str(x)[::-1]

        if str(x) == revised:
            return True
        else:
            return False