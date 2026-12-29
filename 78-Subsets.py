class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        arr = []
        for mask in range(1 << n):
            subset = []
            for i in range(n):
                if (mask >> i) & 1:
                    subset.append(nums[i])
            arr.append(subset)
        return arr
        fhehd