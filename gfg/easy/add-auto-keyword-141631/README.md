# Auto in C++

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given one integer a, float b and  long c variable. Add values of these variables and store the result into an auto variable ans.

 **Examples:** 

```
Input: a = 3, b = 4.2, c = 23
Output: 30.2
Explanation: a + b + c = 30.2

``` ```
Input: a = 2, b = 7.42, c = 100
Output: 109.42
```

## Solution

**Language:** C++  
**Runtime:** 0 s  
**Memory:** N/A  
**Submitted:** 2026-12-21T20:17:25.851Z  

```cpp
#include <iostream>
using namespace std;

int main() {
    int a;
    float b;
    long c;
    cin >> a >> b >> c;

    // code here
    auto ans=a+b+c;

    // printing the ans
    cout << ans << endl;
    return 0;
}
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/add-auto-keyword--141631/1)