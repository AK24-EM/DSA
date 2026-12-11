# Fenwick Tree Algorithm Explanation

## Visual Guide to Understanding Fenwick Trees

### The Problem We're Solving

Given an array of values that frequently change, we need to efficiently:
1. **Update** a single element (point update)
2. **Query** the sum of a range of elements (range query)

**Naive Solution:**
- Update: O(1) - just change the value
- Query: O(n) - sum all elements in range

**Fenwick Tree Solution:**
- Update: O(log n) - update multiple nodes
- Query: O(log n) - sum multiple nodes

---

## How Fenwick Tree Works

### 1. The Key Insight: Binary Decomposition

Every number can be represented as a sum of powers of 2:
```
13 = 8 + 4 + 1 = 2³ + 2² + 2⁰
19 = 16 + 2 + 1 = 2⁴ + 2¹ + 2⁰
```

Fenwick Tree uses this to store **cumulative sums** at strategic positions.

### 2. Tree Structure (n=8 example)

```
Array:    [_, 5, 3, 7, 2, 1, 4, 6, 8]  (index 0 unused)
           0  1  2  3  4  5  6  7  8

Binary:       001 010 011 100 101 110 111 1000
```

**What each tree node stores:**

```
tree[1] (0001) = arr[1]                    = 5         [covers 1 element]
tree[2] (0010) = arr[1..2]                 = 5+3=8     [covers 2 elements]
tree[3] (0011) = arr[3]                    = 7         [covers 1 element]
tree[4] (0100) = arr[1..4]                 = 5+3+7+2=17 [covers 4 elements]
tree[5] (0101) = arr[5]                    = 1         [covers 1 element]
tree[6] (0110) = arr[5..6]                 = 1+4=5     [covers 2 elements]
tree[7] (0111) = arr[7]                    = 6         [covers 1 element]
tree[8] (1000) = arr[1..8]                 = 5+3+7+2+1+4+6+8=36 [covers 8 elements]
```

**Visual Tree Structure:**

```
                    tree[8] (1-8)
                    /            \
            tree[4] (1-4)      tree[6] (5-6)
            /        \             /        \
      tree[2]     tree[3]    tree[5]    tree[7]
       (1-2)        (3)        (5)        (7)
       /    \
   tree[1] (implicit)
     (1)
```

### 3. The Magic Formula: `i & -i`

This extracts the **lowest set bit** (rightmost 1 in binary):

```
i = 6 (binary: 0110)
-i (two's complement): ...11111010
i & -i = 0010 (binary) = 2 (decimal)

Examples:
1 (0001) & -1 = 0001 = 1
2 (0010) & -2 = 0010 = 2
3 (0011) & -3 = 0001 = 1
4 (0100) & -4 = 0100 = 4
5 (0101) & -5 = 0001 = 1
6 (0110) & -6 = 0010 = 2
7 (0111) & -7 = 0001 = 1
8 (1000) & -8 = 1000 = 8
```

**Why it matters:** This tells us:
- How many elements a node covers
- Which parent/child nodes to visit

---

## Core Operations Explained

### Operation 1: Update (Add Delta to Index i)

**Goal:** Add `delta` to `arr[i]` and update all affected cumulative sums.

**Algorithm:**
```python
def add_change(i, delta):
    while i <= n:
        tree[i] += delta
        i += i & -i  # Jump to parent
```

**Example:** Update index 3, add +10

```
Starting at i=3 (0011):
1. Update tree[3] += 10
   i += (3 & -3) = 3 + 1 = 4

2. Update tree[4] += 10
   i += (4 & -4) = 4 + 4 = 8

3. Update tree[8] += 10
   i += (8 & -8) = 8 + 8 = 16 > n, stop
```

**Why this works:** We update all nodes whose range includes index 3.

**Visual path:**
```
tree[3] → tree[4] → tree[8]
  (3)     (1-4)     (1-8)
```

### Operation 2: Query (Prefix Sum from 1 to i)

**Goal:** Calculate sum of `arr[1]` through `arr[i]`.

**Algorithm:**
```python
def prefix_total(i):
    total = 0
    while i > 0:
        total += tree[i]
        i -= i & -i  # Jump to previous non-overlapping range
    return total
```

**Example:** Query prefix sum up to index 7

```
Starting at i=7 (0111):
1. total += tree[7]  (adds arr[7])
   i -= (7 & -7) = 7 - 1 = 6

2. total += tree[6]  (adds arr[5..6])
   i -= (6 & -6) = 6 - 2 = 4

3. total += tree[4]  (adds arr[1..4])
   i -= (4 & -4) = 4 - 4 = 0, stop

Result: tree[7] + tree[6] + tree[4]
      = arr[7] + arr[5..6] + arr[1..4]
      = arr[1..7] ✓
```

**Visual path:**
```
tree[7] → tree[6] → tree[4]
  (7)     (5-6)     (1-4)
  
Covers: [7] + [5,6] + [1,2,3,4] = [1,2,3,4,5,6,7] ✓
```

### Operation 3: Range Query (Sum from L to R)

**Goal:** Calculate sum of `arr[L]` through `arr[R]`.

**Algorithm:**
```python
def range_total(L, R):
    return prefix_total(R) - prefix_total(L - 1)
```

**Example:** Query range [3, 7]

```
prefix_total(7) = sum(arr[1..7])
prefix_total(2) = sum(arr[1..2])

range_total(3, 7) = prefix_total(7) - prefix_total(2)
                  = sum(arr[1..7]) - sum(arr[1..2])
                  = sum(arr[3..7]) ✓
```

---

## Step-by-Step Example

Let's build and query a Fenwick tree for array: [5, 3, 7, 2, 1]

### Initial Build (O(n) method)

```
Array: [_, 5, 3, 7, 2, 1]
       0  1  2  3  4  5

Step 1: Copy to tree
tree = [0, 5, 3, 7, 2, 1]

Step 2: Build using parent relationships
for i in 1..5:
    parent = i + (i & -i)
    if parent <= 5:
        tree[parent] += tree[i]

i=1: parent = 1 + 1 = 2, tree[2] += tree[1] = 3+5 = 8
i=2: parent = 2 + 2 = 4, tree[4] += tree[2] = 2+8 = 10
i=3: parent = 3 + 1 = 4, tree[4] += tree[3] = 10+7 = 17
i=4: parent = 4 + 4 = 8 > 5, skip
i=5: parent = 5 + 1 = 6 > 5, skip

Final tree: [0, 5, 8, 7, 17, 1]
```

**What each node represents:**
```
tree[1] = arr[1]       = 5
tree[2] = arr[1..2]    = 5+3 = 8
tree[3] = arr[3]       = 7
tree[4] = arr[1..4]    = 5+3+7+2 = 17
tree[5] = arr[5]       = 1
```

### Query: prefix_total(4)

```
i=4: total += tree[4] = 17, i = 4 - 4 = 0
Result: 17 = arr[1..4] = 5+3+7+2 ✓
```

### Query: range_total(2, 4)

```
prefix_total(4) = 17  (calculated above)
prefix_total(1):
  i=1: total += tree[1] = 5, i = 1 - 1 = 0
  Result: 5

range_total(2, 4) = 17 - 5 = 12 = arr[2..4] = 3+7+2 ✓
```

### Update: add_change(3, +10)

```
i=3: tree[3] += 10 = 17, i = 3 + 1 = 4
i=4: tree[4] += 10 = 27, i = 4 + 4 = 8 > 5, stop

Updated tree: [0, 5, 8, 17, 27, 1]
```

### Query after update: range_total(2, 4)

```
prefix_total(4) = 27  (now includes the +10)
prefix_total(1) = 5   (unchanged)
range_total(2, 4) = 27 - 5 = 22 = 3+17+2 ✓
```

---

## Why It's O(log n)

The key is that we only visit O(log n) nodes:

**Update path:** Follows parent links upward
- Each step adds the lowest set bit (doubles some power of 2)
- Maximum height = log₂(n)
- Example: 1 → 2 → 4 → 8 → 16 → ... (at most log₂(n) steps)

**Query path:** Removes lowest set bit at each step
- Each step removes one power of 2 from the binary representation
- Maximum steps = number of 1-bits in binary representation ≤ log₂(n)
- Example: 15 (1111) → 14 (1110) → 12 (1100) → 8 (1000) → 0 (4 steps)

---

## Comparison with Alternatives

### Naive Array
```
Update: O(1) - just arr[i] = new_value
Query:  O(n) - sum arr[L..R]

Good for: Static data with few queries
Bad for: Frequent queries on changing data
```

### Prefix Sum Array
```
Build:  O(n) - precompute prefix[i] = sum(arr[0..i])
Query:  O(1) - return prefix[R] - prefix[L-1]
Update: O(n) - rebuild entire prefix array

Good for: Static data with many queries
Bad for: Any updates at all
```

### Fenwick Tree
```
Build:  O(n) - efficient bulk construction
Update: O(log n) - follow parent links
Query:  O(log n) - decompose into ranges

Good for: Frequent updates AND queries
Bad for: Complex range operations (min/max without modifications)
```

### Segment Tree
```
Build:  O(n)
Update: O(log n)
Query:  O(log n) - supports more operations (min, max, GCD, etc.)
Space:  O(4n) - more memory

Good for: Complex range queries (not just sum)
Bad for: Harder to implement, more space
```

**Winner for cumulative sum queries: Fenwick Tree** (simplicity + efficiency)

---

## Common Pitfalls

### 1. Zero-Indexing vs One-Indexing
```python
# WRONG: Using 0-indexed array
tree[0] = ...  # Index 0 must be unused!

# RIGHT: 1-indexed with offset
tree = [0] * (n + 1)  # Index 0 unused, indices 1..n used
```

### 2. Update vs Set
```python
# WRONG: Using add_change for set
tracker.add_change(i, new_value)  # Adds to existing value!

# RIGHT: Track original values
old_value = shadow[i]
delta = new_value - old_value
add_change(i, delta)
```

### 3. Range Query Off-By-One
```python
# WRONG: Forgetting the -1
range_total(L, R) = prefix(R) - prefix(L)  # Excludes arr[L]!

# RIGHT: Include left boundary
range_total(L, R) = prefix(R) - prefix(L - 1)
```

---

## Practice Problems

Try these to deepen understanding:

1. **Modify for 0-indexing:** Adapt the code to use 0-based arrays
2. **Point query in O(1):** Use shadow array instead of range_total(i, i)
3. **2D Fenwick Tree:** Extend to matrix range sum queries
4. **Range update:** Implement efficient range addition using difference arrays
5. **Inversion counting:** Use Fenwick tree to count inversions in O(n log n)

---

## Real-World Applications

1. **E-commerce Inventory:**
   - Track stock levels across warehouses
   - Query total stock in a region
   - Update on sales/restocks

2. **Financial Systems:**
   - Account transaction history
   - Balance queries for date ranges
   - Real-time transaction processing

3. **Game Leaderboards:**
   - Player score updates
   - Rank queries (scores above/below threshold)
   - Tournament bracket management

4. **IoT Sensor Networks:**
   - Aggregate sensor readings
   - Time-range queries
   - Anomaly detection windows

5. **Analytics Dashboards:**
   - Real-time metrics aggregation
   - Historical data querying
   - Rolling window calculations

---

## Summary

**Fenwick Tree = Efficient Cumulative Sums**

- **Core idea:** Binary decomposition of ranges
- **Magic formula:** `i & -i` extracts responsibility
- **Update:** Follow parents upward - O(log n)
- **Query:** Sum non-overlapping ranges - O(log n)
- **Space:** Linear - O(n)
- **Best for:** Frequent updates + range sum queries

**When to use:**
✓ Need both updates and queries to be fast
✓ Only need cumulative sum (not min/max/etc)
✓ Values can be positive or negative
✓ Space efficiency matters

**When NOT to use:**
✗ Static data (use prefix sum array)
✗ Update-only or query-only workload (use naive array)
✗ Need range min/max/GCD (use segment tree)
✗ Need range updates (need additional structure)

---

**Key Takeaway:** Fenwick Tree turns O(n) range queries into O(log n) by cleverly organizing cumulative sums using binary representation. It's elegant, efficient, and practical.
