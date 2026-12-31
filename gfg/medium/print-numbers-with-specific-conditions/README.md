# print-numbers-with-specific-conditions

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T09:33:54.522Z  

```py
class Solution:
    def printNumbers(self, n: int) -> list[int]:
        # code here
        l=[]
        for i in range (1,n+1):
            if i==7:
                break
            else:
                if(i%3==0 or i%6==0):
                    continue
                else:
                    l.append(i)
                    
        return l
                    
        
                
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/print-numbers-with-specific-conditions/1)