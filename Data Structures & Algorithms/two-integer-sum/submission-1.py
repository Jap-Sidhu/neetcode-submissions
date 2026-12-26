class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ht = {}
        i, j = 0, len(nums) - 1
        
        while i <= j:
            if nums[i] in ht:
                return [ht[nums[i]], i] if ht[nums[i]] < i else [i, ht[nums[i]]]
            ht[target - nums[i]] = i
            
            if i != j:
                if nums[j] in ht:
                    return [ht[nums[j]], j] if ht[nums[j]] < j else [j, ht[nums[j]]]
                ht[target - nums[j]] = j
                
            i += 1
            j -= 1

            