class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sCount = {}
        tCount = {}

        for i in range(len(s)):
            if s[i] not in sCount.keys():
                sCount[s[i]] = 1
            else:
                sCount[s[i]] += 1

        for i in range(len(t)):
            if t[i] not in tCount.keys():
                tCount[t[i]] = 1
            else:
                tCount[t[i]] += 1


        return sCount == tCount