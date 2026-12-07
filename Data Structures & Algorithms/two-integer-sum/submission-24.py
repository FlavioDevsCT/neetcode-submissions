class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        alreadyVisited = {}

        for i in range(len(nums)):
            lookingFor = target - nums[i]

            if lookingFor in alreadyVisited:
                return [alreadyVisited[lookingFor], i]
            else:
                alreadyVisited[nums[i]] = i
           
