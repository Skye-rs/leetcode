#
# @lc app=leetcode.cn id=18 lang=python3
#
# [18] 四数之和
#
# https://leetcode.cn/problems/4sum/description/
#
# algorithms
# Medium (36.91%)
# Likes:    2142
# Dislikes: 0
# Total Accepted:    772.2K
# Total Submissions: 2.1M
# Testcase Example:  '[1,0,-1,0,-2,2]\n0'
#
# 给你一个由 n 个整数组成的数组 nums ，和一个目标值 target 。请你找出并返回满足下述全部条件且不重复的四元组 [nums[a],
# nums[b], nums[c], nums[d]] （若两个四元组元素一一对应，则认为两个四元组重复）：
# 
# 
# 0 <= a, b, c, d < n
# a、b、c 和 d 互不相同
# nums[a] + nums[b] + nums[c] + nums[d] == target
# 
# 
# 你可以按 任意顺序 返回答案 。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：nums = [1,0,-1,0,-2,2], target = 0
# 输出：[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
# 
# 
# 示例 2：
# 
# 
# 输入：nums = [2,2,2,2,2], target = 8
# 输出：[[2,2,2,2]]
# 
# 
# 
# 
# 提示：
# 
# 
# 1 <= nums.length <= 200
# -10^9 <= nums[i] <= 10^9
# -10^9 <= target <= 10^9
# 
# 
#

# @lc code=start
class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # 0<=a<b<c<d<n
        nums.sort()
        ans = []
        n = len(nums)
        for a in range(n-3):
            if a > 0 and nums[a] == nums[a-1]:
                continue
            if nums[a] + nums[a+1] + nums[a+2] + nums[a+3] > target:
                break
            if nums[a] + nums[n-3] + nums[n-2] + nums[n-1] < target:
                continue
            
            for b in range(a + 1, n - 2):
                if b > a + 1 and nums[b] == nums[b-1]:
                    continue
                if nums[a] + nums[b] + nums[b+1] + nums[b+2] > target:
                    break
                if nums[a] + nums[b] + nums[n-2] + nums[n-1] < target:
                    continue
                j = b + 1
                k = n - 1
                while j < k:
                    if nums[a] + nums[b] + nums[j] + nums[k] == target:
                        ans.append([nums[a], nums[b], nums[j], nums[k]])
                        j += 1
                        while j < k and nums[j] == nums[j-1]:
                            j += 1
                        k -= 1
                        while k > j and nums[k] == nums[k+1]:
                            k -= 1
                    elif nums[a] + nums[b] + nums[j] + nums[k] < target:
                        j += 1
                    else:
                        k -= 1
        return ans
# @lc code=end

