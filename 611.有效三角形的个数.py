#
# @lc app=leetcode.cn id=611 lang=python3
#
# [611] 有效三角形的个数
#
# https://leetcode.cn/problems/valid-triangle-number/description/
#
# algorithms
# Medium (55.50%)
# Likes:    707
# Dislikes: 0
# Total Accepted:    161.3K
# Total Submissions: 290.5K
# Testcase Example:  '[2,2,3,4]'
#
# 给定一个包含非负整数的数组 nums ，返回其中可以组成三角形三条边的三元组个数。
# 
# 
# 
# 示例 1:
# 
# 
# 输入: nums = [2,2,3,4]
# 输出: 3
# 解释:有效的组合是: 
# 2,3,4 (使用第一个 2)
# 2,3,4 (使用第二个 2)
# 2,2,3
# 
# 
# 示例 2:
# 
# 
# 输入: nums = [4,2,3,4]
# 输出: 4
# 
# 
# 
# 提示:
# 
# 
# 1 <= nums.length <= 1000
# 0 <= nums[i] <= 1000
# 
# 
#

# @lc code=start
from scipy.signal import convolve

class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        # 推演可得 三条边 i<=j<=k 只需满足 i+j>k 即可成立三角形条件
        # 思路：先排序，固定最长边k，双指针i,j分别指向k的前两条边，满足条件则j前面所有数都满足条件，累计个数后j左移；不满足条件则i右移 此解法时间复杂度O(n^2)
        # nums.sort()
        # ans = 0
        # n = len(nums)
        # for k in range(n-1, 1, -1):
        #     if nums[0] + nums[1] > nums[k]: # 最短的两条边都大于最长边，说明后面所有数都满足条件
        #         ans +=  k*(k-1)*(k+1) // 6      # nums[0]到nums[k] 任选三个数
        #         break
        #     if nums[k-1] + nums[k-2] <= nums[k]: # 次长的两条边都不大于最长边，说明前面所有数都不满足条件
        #         continue
        #     i, j = 0, k - 1
        #     while i < j:``
        #         if nums[i]+nums[j]> nums[k]:
        #             ans += j - i
        #             j -= 1
        #         else:
        #             i += 1
        # return ans
        # 解法二： 实际上该问题退化为，nums数组中，三元组组合数问题，全部组合 - 不满足条件的组合数（i+j<=k的组合数） 实质上是统计i+j的频率，这样我们就能想到多项式系数与幂次的关系，x^i * x^j = x^(i+j)，所以我们可以把nums数组中的数当做幂次，统计每个幂次的频率，得到一个多项式系数表，系数表中第i项的值就是x^i的系数，也就是nums数组中值为i的数的个数。然后我们对这个多项式进行自乘，得到一个新的多项式，这个多项式中x^(i+j)的系数就是i+j的频率，也就是nums数组中值为i+j的数的个数。最后我们遍历这个新的多项式，统计满足条件i+j<=k的组合数即可。
        # 求卷积对应自乘，1）自交重复计算，当幂次是偶数时，减去自己和自己配对的情况 2）剩余幂次重复计算了 a+b 和 b+a （a≠b)的情况，除以2
        mx = max(nums)
        cnt = [0]*(mx+1) # 统计每个数的频率,要统计到最大值cnt[mx]
        for x in nums:
            cnt[x]+=1
        
        c0 = cnt[0] # 0的个数
        cnt[0] = 0 # 0不能作为边长
        ans = comb((len(nums)-c0), 3) # 计算全部组合数
        
        cnt2 = convolve(cnt, cnt).round().tolist() # 浮点数误差的NumPy数组，转回为整数列表
        sm = 0
        for k in range(1, mx+1):
            if k % 2 == 0:
                cnt2[k] -= cnt[k // 2]
            cnt2[k] //= 2
            sm += cnt2[k] # 统计i+j=k的组合数全部
            ans -= sm * cnt[k] # i+j<=k的方案数，乘以k的个数，就是不满足条件的组合数，减去即可
        return ans
        
            
        
# @lc code=end

