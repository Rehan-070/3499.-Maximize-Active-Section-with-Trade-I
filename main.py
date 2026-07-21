class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        ones = s.count('1')
        ans = ones

        # Augment with virtual 1's
        t = "1" + s + "1"

        # Group consecutive characters
        groups = []
        cur = t[0]

        for ch in t[1:]:
            if ch == cur[-1]:
                cur += ch
            else:
                groups.append(cur)
                cur = ch
        groups.append(cur)

        # Look for: 0-block | 1-block | 0-block
        for i in range(1, len(groups) - 1):
            if (
                groups[i][0] == '1'
                and groups[i - 1][0] == '0'
                and groups[i + 1][0] == '0'
            ):
                gain = len(groups[i - 1]) + len(groups[i + 1])
                ans = max(ans, ones + gain)

        return ans
