
<h2><a href="https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters">2086. Minimum Number of Food Buckets to Feed the Hamsters</a></h2>
<img src='https://img.shields.io/badge/Difficulty-Medium-yellow' alt='Difficulty: Medium' />
<hr>

<p>You are given a 0-indexed string <code>hamsters</code> where:</p>

<ul>
<li><code>'H'</code> indicates that there is a hamster at that index.</li>
<li><code>'.'</code> indicates that the index is empty.</li>
</ul>

<p>You can place food buckets at empty indices to feed the hamsters.</p>

<p>A hamster can be fed if there is at least one food bucket immediately to its left or right.</p>

<p>Return the minimum number of food buckets needed to feed all the hamsters, or <code>-1</code> if it is impossible.</p>

---

### Example 1

<pre>
Input: hamsters = "H..H"
Output: 2
Explanation:
We place two food buckets at indices 1 and 2.
Both hamsters can now be fed.
</pre>

### Example 2

<pre>
Input: hamsters = ".H.H."
Output: 1
Explanation:
We place one food bucket at index 2.
It feeds both hamsters.
</pre>

### Example 3

<pre>
Input: hamsters = ".HHH."
Output: -1
Explanation:
The hamster at index 2 cannot be fed because
both its adjacent positions contain hamsters.
</pre>

---

### Constraints

<ul>
<li>1 ≤ hamsters.length ≤ 10⁵</li>
<li>hamsters[i] is either 'H' or '.'.</li>
</ul>

---

# Solution

### Approach (Greedy)

**Key idea:**

We iterate through the string from left to right and place buckets whenever a hamster is not already fed.

Whenever possible, we prefer placing a bucket to the right of the current hamster because it can potentially feed the next hamster as well.

If the right position is unavailable, we try the left position. If neither position is empty, it is impossible to feed that hamster.

### Steps

1. Initialize `buckets = 0`.
2. Iterate through the string from left to right.
3. If the current character is `'H'`:
   - If the right position exists and is `'.'`:
     - Place a bucket there.
     - Increment `buckets`.
     - Skip the next two positions because the bucket can also feed the hamster two positions ahead.
   - Otherwise, if the left position exists and is `'.'`:
     - Place a bucket on the left.
     - Increment `buckets`.
   - Otherwise:
     - Return `-1` because the hamster cannot be fed.
4. Return `buckets`.

---

### Complexity

- <strong>Time Complexity:</strong> O(n) — We traverse the string once.
- <strong>Space Complexity:</strong> O(1) — We use only a constant amount of extra space.

---

### Tags

string, greedy, dynamic programming 
