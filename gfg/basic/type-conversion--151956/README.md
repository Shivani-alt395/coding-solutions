# Type Conversion

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given a double value  **d**, typecast it to an integer value and print it.

 **Example:** 

```
Input: d = 10.23
Output: 10
Explanation: The integer value of 10.23 is 10
```

```
Input: d = 19.1
Output: 19
```

## Solution

**Language:** C++  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T11:05:26.629Z  

```cpp
#include <iostream>
using namespace std;

int main() {
    double d;
    cin >> d;

    // code here
    int num = (int)d;
    
    cout<<num;

    return 0;
}

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/type-conversion--151956/1)