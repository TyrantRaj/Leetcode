class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        result = []

        for i in range(len(s2)):
            if len(result) < len(s1):
                result.append(s2[i])
            else:
                if sorted(result) == sorted(s1):
                    return True
                else:
                    result.pop(0)
                    result.append(s2[i])

        if sorted(result) == sorted(s1):
            return True

        return False