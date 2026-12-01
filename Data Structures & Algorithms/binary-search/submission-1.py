class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            if target > nums[middle]:
                left = middle + 1
                continue
            elif target < nums[middle]:
                right = middle -1
                continue
            else:
                return middle
        
        return -1