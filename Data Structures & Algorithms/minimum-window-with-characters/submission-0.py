class Solution:
    def containsSubstring(self, d, ref):
        for key, freq in ref.items():
            if d.get(key, 0) < freq:
                return False
        return True

    def minWindow(self, s: str, t: str) -> str:
        left = 0
        right = 0
        ref = {}
        d = {}
        bestLeft = 0
        shortest = float("inf")

        for i in range(len(t)):
            if t[i] not in ref:
                ref[t[i]] = 0
            ref[t[i]] += 1

        while right < len(s):

            if s[right] not in d:
                d[s[right]] = 0
            d[s[right]] += 1

            while self.containsSubstring(d, ref):
                length = right - left + 1

                if length < shortest:
                    shortest = length
                    bestLeft = left

                d[s[left]] -= 1
                left += 1
                length -= 1

            right += 1
        
        if shortest == float("inf"):
            return ""
            
        return s[bestLeft : bestLeft + shortest]

# start the window from nothing
# grow right until the window contains all of t, adding to the frequency
# map all along
# then start shrinking left as long as it contains everything
# record the shortest global counter, then shrink one more past
# then start growing the right again, repeat until right = end