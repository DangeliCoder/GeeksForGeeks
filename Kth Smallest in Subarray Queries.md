## 01. Kth Smallest in Subarray Queries

The problem can be found at the following link: [Question Link](https://www.geeksforgeeks.org/problems/easy-query3301/1)

### Problem Description

**Task:** Given an integer array arr[] and a 2D array queries[][], where each query is represented as [l, r, k], find the kth smallest element in the subarray nums[l...r] (using 1-based indexing). Return an array containing the answer for each query in the same order.Examples:Input: arr[] = [4, 1, 2, 2, 3], queries[][] = [[1, 5, 2], [3, 5, 3]]

#### Examples

##### Example 1

- **Output:**
```text
[2, 3]
```
- **Explanation:** For the 1st query 2nd smallest in [1, 5] is 2. For the 2nd query 3rd smallest in [3, 5] is 3.

##### Example 2

- **Input:**
```text
arr[] = [1, 2, 3, 4, 5], queries[][] = [[2, 5, 1]]
```
- **Output:**
```text
[2]
```
- **Explanation:** The 1st smallest in [2, 5] is 2.

### Time and Auxiliary Space Complexity

- **Expected Time Complexity:** O(n log n)
- **Expected Auxiliary Space Complexity:** O(n)

### Accepted Solutions (2)

#### Solution 1 (Python)

- **Submitted:** 2026-12-09 05:52:32
- **Status:** Correct
- **Marks:** 0

```python
import bisect

class Solution:
    def __init__(self):
        self.seg_tree = []
        self.nodes_count = 1

    def insert(self, prev_root, l, r, pos):
        cur_node = self.nodes_count
        while len(self.seg_tree) <= cur_node:
            self.seg_tree.append([0, 0, 0])
        self.seg_tree[cur_node][0] = self.seg_tree[prev_root][0]
        self.seg_tree[cur_node][1] = self.seg_tree[prev_root][1]
        self.seg_tree[cur_node][2] = self.seg_tree[prev_root][2]
        self.seg_tree[cur_node][2] += 1
        self.nodes_count += 1
        if l == r:
            return cur_node
        m = (l + r) // 2
        if pos <= m:
            self.seg_tree[cur_node][0] = self.insert(self.seg_tree[prev_root][0], l, m, pos)
        else:
            self.seg_tree[cur_node][1] = self.insert(self.seg_tree[prev_root][1], m + 1, r, pos)
        return cur_node

    def query(self, left_r, right_r, l, r, k):
        if l == r:
            return l
        left_pos = self.seg_tree[self.seg_tree[right_r][0]][2] - self.seg_tree[self.seg_tree[left_r][0]][2]
        m = (l + r) // 2
        if k <= left_pos:
            return self.query(self.seg_tree[left_r][0], self.seg_tree[right_r][0], l, m, k)
        return self.query(self.seg_tree[left_r][1], self.seg_tree[right_r][1], m + 1, r, k - left_pos)

    def findQuery(self, arr, queries):
        # code here
        roots = [0] * (len(arr) + 1)
        arr2 = sorted(set(arr))
        for i in range(len(arr)):
            pos = bisect.bisect_left(arr2, arr[i])
            roots[i + 1] = self.insert(roots[i], 0, len(arr2) - 1, pos)
        res = []
        for q in queries:
            pos = self.query(roots[q[0] - 1], roots[q[1]], 0, len(arr2) - 1, q[2])
            res.append(arr2[pos])
        return res
```

#### Solution 2 (Python)

- **Submitted:** 2026-12-09 04:27:15
- **Status:** Correct
- **Marks:** 4

```python
import bisect

class Solution:
    def __init__(self):
        self.seg_tree = []
        self.nodes_count = 1

    def insert(self, prev_root, l, r, pos):
        cur_node = self.nodes_count
        self.seg_tree[cur_node][0] = self.seg_tree[prev_root][0]
        self.seg_tree[cur_node][1] = self.seg_tree[prev_root][1]
        self.seg_tree[cur_node][2] = self.seg_tree[prev_root][2]
        self.seg_tree[cur_node][2] += 1
        self.nodes_count += 1
        if l == r:
            return cur_node
        m = (l + r) // 2
        if pos <= m:
            self.seg_tree[cur_node][0] = self.insert(self.seg_tree[prev_root][0], l, m, pos)
        else:
            self.seg_tree[cur_node][1] = self.insert(self.seg_tree[prev_root][1], m + 1, r, pos)
        return cur_node

    def query(self, left_r, right_r, l, r, k):
        if l == r:
            return l
        left_pos = self.seg_tree[self.seg_tree[right_r][0]][2] - self.seg_tree[self.seg_tree[left_r][0]][2]
        m = (l + r) // 2
        if k <= left_pos:
            return self.query(self.seg_tree[left_r][0], self.seg_tree[right_r][0], l, m, k)
        return self.query(self.seg_tree[left_r][1], self.seg_tree[right_r][1], m + 1, r, k - left_pos)

    def findQuery(self, arr, queries):
        # code here
        [self.seg_tree.append([0, 0, 0]) for _ in range(len(arr) * 20)]
        roots = [0] * (len(arr) + 1)
        arr2 = sorted(set(arr))
        for i in range(len(arr)):
            pos = bisect.bisect_left(arr2, arr[i])
            roots[i + 1] = self.insert(roots[i], 0, len(arr2) - 1, pos)
        res = []
        for q in queries:
            pos = self.query(roots[q[0] - 1], roots[q[1]], 0, len(arr2) - 1, q[2])
            res.append(arr2[pos])
        return res
```

*Generated on: 09/12/2026, 02:07:34*