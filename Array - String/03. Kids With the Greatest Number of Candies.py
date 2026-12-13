#1431. Kids With the Greatest Number of Candies — Easy — Array / String

#Solution:
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        booleanList = []
        maximum = max(candies)

        for i in range(len(candies)):
            
            if candies[i]+extraCandies >= maximum:
                booleanList.append(True)
            else: booleanList.append(False)
            
        return booleanList

#Submission - https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/submissions/2216039614/?envType=study-plan-v2&envId=leetcode-75
      
#Explanation:
#My first submission was inefficient because i was adding the extra candies and comparing it with all other kids.
#Then changed my approach and got the maximum value first and compared all against it.
