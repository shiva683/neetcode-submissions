class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26
        left = 0
        max_freq = 0

        for right, ch in enumerate(s):
            idx = ord(ch) - ord("A")
            count[idx] += 1
            if count[idx] > max_freq:
                max_freq = count[idx]

            if (right - left + 1) - max_freq > k:
                count[ord(s[left]) - ord("A")] -= 1
                left += 1

        return len(s) - left