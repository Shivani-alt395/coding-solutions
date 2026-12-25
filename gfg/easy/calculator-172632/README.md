# Calculator

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two numbers  **a**  and  **b**. You need to perform basic mathematical operations on them. You will be provided an integer named as **optr.** 

- If the operator equals to **1** add a and b, then print the result.
- If the operator equals to **2** subtract b from a, then print the result.
- If the operator equals to **3** multiply a and b, then print the result.
- If the operator equals to any other number, print "Invalid Input"(without quotes).

 **Examples:** 

```
Input: a = 1, b = 2, optr = 3
Output: 2
Explanation: 1 * 2 = 2
``` ```
Input: a = 2, b = 2, optr = 2
Output: 0
Explanation: 2 - 2 = 0
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T11:04:11.154Z  

```py
a = int(input())
b = int(input())
optr = int(input())

# code here
match optr:
    case 1:
        c=a+b
        print(c)
    case 2:
        c=a-b
        print(c)
    case 3:
        c=a*b
        print(c)
    case _:
        print("Invalid Input")
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/calculator--172632/1)