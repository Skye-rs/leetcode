public class Solution11 {
    public int maxArea(int[] height) {
        int n = height.length - 1;
        int maxArea = 0;
        // for (int x = 1; x <= n; x++) {
        // for (int i = 0; i + x <= n; i++) {
        // int area = Math.min(height[i], height[i + x]) * x;
        // maxArea = Math.max(maxArea, area);
        // }
        // }
        // 时间复杂度O(n)
        // 空间复杂度O(1) 实际上是移动逻辑要想明白，固定最边的短边，中间的长边不可能比这个短边更长，矩形面积一定变小。所以移动短边，直到两边重合
        int left = 0, right = n;
        while (left < right) {
            int area = Math.min(height[left], height[right]) * (right - left);
            maxArea = Math.max(maxArea, area);
            if (height[left] < height[right]) {
                left++;
            } else {
                right--;
            }
        }
        return maxArea;
    }

    public static void main(String[] args) {
        Solution11 solution = new Solution11();
        int[] height = { 1, 8, 6, 2, 5, 4, 8, 3, 7 };
        System.out.println(solution.maxArea(height));
    }
}
