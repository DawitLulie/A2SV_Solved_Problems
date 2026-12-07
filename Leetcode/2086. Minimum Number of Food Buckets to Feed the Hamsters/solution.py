class Solution:
    def minimumBuckets(self, string: str) -> int:
        s = list(string)
        change = 0
        
        for i in range(len(s)):
            print(s[i])
            if s[i] == "H":
                if i > 0 and s[i-1] == "D":
                    continue
                
                elif i+1 < len(s) and s[i+1] == ".":
                    s[i+1] = "D"
                    change += 1

                elif i > 0 and s[i-1] == ".":
                        change += 1
                
                else:
                    return -1

        return change
        