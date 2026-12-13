#605. Can Place Flowers — Easy — Array / String

#Solution: 
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        planted = 0 

        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                left_spot = (i == 0) or (flowerbed[i-1] == 0)
                right_spot = (i == len(flowerbed) - 1) or (flowerbed[i+1] == 0)

                if left_spot and right_spot:
                    flowerbed[i] += 1
                    planted += 1
        return planted >= n            

#Submission Link: https://leetcode.com/problems/can-place-flowers/submissions/2216124580/?envType=study-plan-v2&envId=leetcode-75

#Explanation:
#Since a flower can be planted only when its neighbors are empty or no neighbors.
#We check if both sides are empty or if the spot is on the beginning or the end.
#if planted, increament the spot and count
