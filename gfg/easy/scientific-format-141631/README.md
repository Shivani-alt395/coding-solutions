# Scientific Format

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

There are times when your answer is a  **double** data type and you want to show the same in scientific format. You need to take a double data type variable as   **a** and output its value in scientific format upto 4 precision **.** 

 **Examples :** 

```
Input: a = 5.43 
Output: 5.4300e+00
```

## Solution

**Language:** C++  
**Runtime:** 0 s  
**Memory:** N/A  
**Submitted:** 2026-12-21T20:20:57.638Z  

```cpp
#include <iostream>
using namespace std;

int main() {
    // code here
    double a;
    cin>>a;
    
    cout<<scientific<<setprecision(4)<<a<<endl;
    

    return 0;
}
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/scientific-format--141631/1)