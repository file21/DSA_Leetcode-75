#345. Reverse Vowels of a String

#Solution:

class Solution:
    def reverseWords(self, s: str) -> str:
        reversed_words = []
        left = len(s) - 1
        right = left

        while left >= 0:
            if s[left] == " ":
                if left < right:
                    reversed_words.append(s[left + 1:right + 1])
                right = left - 1
            left -= 1

        if right >= 0:
            reversed_words.append(s[:right + 1])

        return " ".join(reversed_words)

  #Submission Link: https://leetcode.com/problems/reverse-words-in-a-string/submissions/2219355901/?envType=study-plan-v2&envId=leetcode-75

#Explaination: 
#I opted for two pointers solution.
#Two pointers will be initialized at the end of the string and the left will move to left until it gets a space.
#It will slice the last word and move on to left.
