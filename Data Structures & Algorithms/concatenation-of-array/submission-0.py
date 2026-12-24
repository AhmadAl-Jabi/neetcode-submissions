
class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        # allocate the storage right away
        n = len(nums)
        output_arr = [0] * 2 * n
        
        # loop over original array and paste into both indices 
        for i in range(n):
            output_arr[i] = output_arr[i+n] = nums[i]
        return output_arr       