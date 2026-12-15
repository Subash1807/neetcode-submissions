class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count1 = 0
        count2 = 0
        ele1 = 0
        ele2 = 0

        for i in range(len(nums)):
            if nums[i] != ele2 and count1 == 0:
                count1 += 1
                ele1 = nums[i]
            elif nums[i] != ele1 and count2 == 0:
                count2 += 1
                ele2 = nums[i]
            elif nums[i] == ele1:
                count1 += 1
            elif nums[i] == ele2:
                count2 += 1 
            else:
                count1 -= 1
                count2 -= 1
        
        count1 = count2 = 0 
        for i in range(len(nums)):
            if nums[i] == ele1:
                count1 += 1 
            elif nums[i] == ele2:
                count2 += 1
        
        res = []
        if count1 > len(nums)//3:
            res.append(ele1)
        if count2 > len(nums)//3:
            res.append(ele2)
        
        return res