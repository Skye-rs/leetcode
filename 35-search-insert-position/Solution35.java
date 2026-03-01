/*
 * @lc app=leetcode.cn id=35 lang=java
 *
 * [35] 搜索插入位置
 */

// @lc code=start
class Solution35 {
    public int searchInsert(int[] nums, int target) {
        int left = 0, right = nums.length;
        while (left < right) {
            int mid = left + ((right - left) / 2);
            if (nums[mid] == target) {
                return mid;
            } else if (nums[mid] > target) {
                right = mid;
            } else if (nums[mid] < target) {
                left = mid + 1;
            }
        }
        return right;
    }

    public static void main(String[] args) {
        Solution35 solution = new Solution35();
        int[] nums = { 1, 3, 4, 6 };
        int target = 7;
        System.out.println(solution.searchInsert(nums, target));
    }
}
// @lc code=end