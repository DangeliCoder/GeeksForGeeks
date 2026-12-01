## 01. Sum of a Numpy Array

The problem can be found at the following link: [Question Link](https://www.geeksforgeeks.org/problems/find-the-sum-of-all-elements-in-a-numpy-array/1?selectedLang=python3)

### Problem Description

**Task:** Given a 1-dimensional NumPy array arr of size n, find the sum of all elements present in the array.Examples :Input: arr = np.array([1, 2, 3, 4, 5])

#### Examples

##### Example 1

- **Output:**
```text
15
```
- **Explanation:** The sum of all elements in the array is 10 + 20 + 30 = 60.

### Time and Auxiliary Space Complexity

- **Expected Time Complexity:** O(n)
- **Expected Auxiliary Space Complexity:** O(1)

### Accepted Solutions (2)

#### Solution 1 (Python)

- **Submitted:** 2026-12-01 22:02:16
- **Status:** Correct
- **Marks:** 0

```python
class Solution:
    def sumOfElements(self, arr):
        # code here
        return arr.sum()
```

#### Solution 2 (Python)

- **Submitted:** 2026-04-28 08:15:31
- **Status:** Correct
- **Marks:** 2

```python
def sum_of_elements(arr):
    # Code Here
    return arr.sum()
```

*Generated on: 01/12/2026, 17:32:57*