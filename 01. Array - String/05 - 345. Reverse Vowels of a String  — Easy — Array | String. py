#345. Reverse Vowels of a String — Easy — Array / String

#Solution:
class Solution:
    def reverseVowels(self, s: str) -> str:
        chars = list(s)
        vowels = set("aeiouAEIOU")
        left = 0
        right = len(chars) -1 

        while left < right:
            while left < right and chars[left] not in vowels:
                left += 1
            while left < right and chars[right] not in vowels:    
                right -= 1
            
            chars[left], chars[right] = chars[right], chars[left]
            left += 1
            right -= 1
    
        return "".join(chars)        

#Submission Link: https://leetcode.com/problems/reverse-vowels-of-a-string/?envType=study-plan-v2&envId=leetcode-75
      
#Explanation:
#Since it's swapping task, i used two pointers to go through the string until both of them get into a volwel char.
#when they found the char they replace and move on.
#if the number of volwels is odd, the middle char wont replace anyway so having two pointers breaks nothing.
