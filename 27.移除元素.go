/*
 * @lc app=leetcode.cn id=27 lang=golang
 *
 * [27] 移除元素
 */

// @lc code=start
func removeElement(nums []int, val int) int {
	int back_p = len(nums)-1
	int cnt_var = 0
    for i := 0; i < len(nums); {
		if nums[i] == val {
			while back_p > i && nums[back_p] != val {
				back_p--
			}
			nums[i], nums[back_p] = nums[back_p], nums[i]
			cnt_var++
		} 
	}
	return len(nums) - cnt_var
}
// @lc code=end

