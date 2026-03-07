
public class Solution2105 {
    public int minimumRefill(int[] plants, int capacityA, int capacityB) {
        int ans = 0;
        int alice = 0, bob = plants.length - 1;
        int alice_capacity = capacityA, bob_capacity = capacityB;
        while (alice < bob) {
            if (alice_capacity < plants[alice]) {
                alice_capacity = capacityA;
                ans++;
            }
            alice_capacity -= plants[alice++];

            if (bob_capacity < plants[bob]) {
                bob_capacity = capacityB;
                ans++;
            }
            bob_capacity -= plants[bob--];
        }
        if (alice == bob && Math.max(alice_capacity, bob_capacity) < plants[alice]) {
            ans++;
        }
        return ans;
    }

    public static void main(String[] args) {
        Solution2105 solution = new Solution2105();
        int[] plants = { 7, 7, 7, 7, 7, 7, 7 };
        int capacityA = 8, capacityB = 7;
        System.out.println(solution.minimumRefill(plants, capacityA, capacityB));
    }
}
