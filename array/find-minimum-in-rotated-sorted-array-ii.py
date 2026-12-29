class Solution:
    def findMin(self, nums: List[int]) -> int:
        return min(nums)
        '''
        answer = float('inf')
        low, high = 0, len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > nums[mid + 1]:
                return nums[mid + 1]
            if mid - 1 >= 0 and nums[mid - 1] > nums[mid]:
                return nums[mid]

            if nums[mid] <= nums[high]:
                answer = min(answer, nums[mid])
                high = mid - 1
            else:
                low = mid + 1

        return min(nums[low], answer)
        '''