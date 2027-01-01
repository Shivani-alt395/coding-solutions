# binary-number-to-decimal-number3525

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T17:45:32.134Z  

```py
class Solution:
	def binaryToDecimal(self, b):
		# code here
		d=0
		n=len(b)
		for i in range(n-1,-1,-1):
		    d=d+pow(2,(n-1-i))*int(b[i])
		return d
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/binary-number-to-decimal-number3525/1)