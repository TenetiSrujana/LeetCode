'''class Solution:
    def jump(self, nums):
        n = len(nums)
        def solve(i):
            if i >= n - 1:
                return 0
            ans = float('inf')
            for j in range(1, nums[i] + 1):
                ans = min(ans, 1 + solve(i + j))
            return ans
        return solve(0)
# Time Complexity: O(2^n)
# Space Complexity: O(n)
'''

# optimal
class Solution:
    def jump(self, nums):
        jumps = 0
        end = 0
        farthest = 0
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                jumps += 1
                end = farthest
        return jumps
# Time Complexity: O(n)
# Space Complexity: O(1)
