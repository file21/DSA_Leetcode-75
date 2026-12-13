# 1071. Greatest Common Divisor of Strings — Easy — Array / String

#Solution:
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""

        a = len(str1)
        b = len(str2)
        while b != 0:
            remainder = a % b
            a = b
            b = remainder

        return str1[:a]

#Submission Link: https://leetcode.com/problems/greatest-common-divisor-of-strings/?envType=study-plan-v2&envId=leetcode-75

#Explanation: 
#If two words are made from the same chunk of characters, they must be palindrome while concatinated.
#After the palindromeness check, we can easily get their gcf using the Euclidean algorithm and slice the gcd chunk.
       


        
    
