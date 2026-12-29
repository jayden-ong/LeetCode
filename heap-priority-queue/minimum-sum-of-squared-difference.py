class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        max_difference = 0
        differences_dict = defaultdict(int)
        for i in range(len(nums1)):
            difference = abs(nums1[i] - nums2[i])
            differences_dict[difference] += 1
            max_difference = max(max_difference, difference)
        num_subs_left = k1 + k2

        while max_difference > 0 and num_subs_left > 0:
            num_removed = min(differences_dict[max_difference], num_subs_left)
            differences_dict[max_difference] -= num_removed
            differences_dict[max_difference - 1] += num_removed
            num_subs_left -= num_removed
            max_difference -= 1
        
        answer = 0
        for difference in differences_dict:
            answer += differences_dict[difference] * (difference) ** 2
        return answer