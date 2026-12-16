# n="My Name is John"
# words = n.split()
# print(words)

# last_word = words[-1]
# print(len(last_word))

def last_word_len(s:str):
    words = s.split()
    last_word = words[-1]
    return len(last_word)
s=input("enter string: ")
print(last_word_len(s))

class Solution(object):
    def lengthOfLastWord(self, s):
        words = s.split()
        last_word = words[-1]
        return len(last_word)

s = input("enter string: ")
sol = Solution()
print(sol.lengthOfLastWord(s))
