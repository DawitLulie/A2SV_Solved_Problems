
<h2><a href="https://leetcode.com/problems/minimum-average-difference">2256. Minimum Average Difference</a></h2>
<img src='https://img.shields.io/badge/Difficulty-Medium-yellow' alt='Difficulty: Medium' />
<hr>

<p>You are given a 0-indexed integer array <code>nums</code> of length <code>n</code>.</p>

<p>The average difference of index <code>i</code> is the absolute difference between:</p>

<ul>
<li>The average of the first <code>i + 1</code> elements of <code>nums</code>.</li>
<li>The average of the remaining <code>n - i - 1</code> elements of <code>nums</code>.</li>
</ul>

<p>Both averages are rounded down to the nearest integer.</p>

<p>Return the index with the minimum average difference. If there are multiple indices with the same minimum average difference, return the smallest index.</p>

---

### Example 1

<pre>
Input: nums = [2,5,3,9,5,3]
Output: 3
Explanation:
The average differences are:
- Index 0: |2 - 5| = 3
- Index 1: |3 - 5| = 2
- Index 2: |3 - 5| = 2
- Index 3: |4 - 4| = 0
- Index 4: |4 - 3| = 1
- Index 5: |4 - 0| = 4

The minimum average difference is 0 at index 3.
</pre>

### Example 2

<pre>
Input: nums = [0]
Output: 0
Explanation:
There is only one index, so the answer is 0.
</pre>

---

### Constraints

<ul>
<li>1 ≤ nums.length ≤ 10⁵</li>
<li>0 ≤ nums[i] ≤ 10⁵</li>
</ul>

---

# Solution

### Approach (Prefix Sum + Greedy)

**Key idea:**

We use a prefix sum to efficiently calculate the average of the left and right parts without repeatedly summing the array.

The total sum of the array is calculated first. Then, while traversing the array, we maintain the prefix sum and calculate the average difference at each index.

### Steps

1. Calculate the total sum of the array using `totalSum`.
2. Initialize:
   - `prefixSum = 0`
   - `minDiff = INT_MAX`
   - `answer = 0`
3. Iterate through the array:
   - Add the current element to `prefixSum`.
   - Calculate the left average:
     - `leftAvg = prefixSum / (i + 1)`
   - Calculate the right average:
     - If `i == n - 1`, set `rightAvg = 0`.
     - Otherwise, `rightAvg = (totalSum - prefixSum) / (n - i - 1)`.
   - Calculate the absolute difference between the two averages.
   - If the difference is smaller than `minDiff`:
     - Update `minDiff`.
     - Update `answer = i`.
4. Return `answer`.

### Complexity

- <strong>Time Complexity:</strong> O(n) — We traverse the array once after calculating the total sum.
- <strong>Space Complexity:</strong> O(1) — We use only a constant amount of extra space.

---

### Tags

array, prefix sum
