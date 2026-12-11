# Inventory Stock Change Tracker

**Case Study No. 43** - A Fenwick Tree (Binary Indexed Tree) implementation for efficiently tracking warehouse inventory stock changes with range queries.

## Problem Statement

A warehouse records stock changes by product index and must quickly calculate total stock movement over any index interval. Changes can be positive (restocks) or negative (sales, damage), and the system must support:

- **Point updates**: Adding stock changes at specific product indices
- **Range queries**: Computing total stock movement across product ranges
- **Efficiency**: Fast updates and queries even with millions of products

## Why Fenwick Tree?

A Fenwick Tree (Binary Indexed Tree) is the ideal data structure for this problem because:

1. **Logarithmic time complexity**: Both updates and queries run in O(log n) time
2. **Space efficient**: Only requires O(n) space
3. **Simple implementation**: Easier to implement than segment trees
4. **Flexible**: Supports negative values and arbitrary updates

### Comparison with Alternatives

| Operation | Naive Array | Fenwick Tree | Segment Tree |
|-----------|-------------|--------------|--------------|
| Point Update | O(1) | O(log n) | O(log n) |
| Range Query | O(n) | O(log n) | O(log n) |
| Space | O(n) | O(n) | O(4n) |
| Implementation | Trivial | Simple | Complex |

For large n with frequent queries, Fenwick Tree provides the best balance of performance and simplicity.

## Files

- **fenwick_tree.py** - Core implementation with `InventoryStockTracker` and `MovementLedger` classes
- **test_fenwick_tree.py** - Comprehensive test suite with 26 test cases
- **demo.py** - Interactive demonstration and performance benchmarks
- **README.md** - This documentation

## Installation

No external dependencies required. Uses Python 3 standard library only.

```bash
# Clone or download the project
cd DSA

# Run tests
python3 -m pytest test_fenwick_tree.py -v

# Or using unittest
python3 test_fenwick_tree.py

# Run demo
python3 demo.py

# Interactive mode
python3 demo.py --interactive
```

## Usage Examples

### Basic Operations

```python
from fenwick_tree import InventoryStockTracker

# Create tracker for 5 products
tracker = InventoryStockTracker(5)

# Record stock changes
tracker.add_change(1, 10)    # Product 1: +10 (restock)
tracker.add_change(3, 5)     # Product 3: +5 (restock)
tracker.add_change(3, -2)    # Product 3: -2 (sale)

# Query ranges
print(tracker.range_total(1, 3))  # Output: 13
print(tracker.range_total(2, 3))  # Output: 3
print(tracker.grand_total())      # Output: 13

# Set absolute values
tracker.set_change(2, 100)        # Set product 2 to exactly 100
print(tracker.get_change(2))      # Output: 100
```

### Bulk Initialization

```python
# Initialize with existing data - O(n) time
initial_changes = [10, -5, 20, 0, -3]
tracker = InventoryStockTracker(5, initial_changes=initial_changes)
print(tracker.grand_total())  # Output: 22
```

### Movement Ledger (Net vs Gross)

```python
from fenwick_tree import MovementLedger

ledger = MovementLedger(10)

# Record movements
ledger.record(1, 1000)   # Inflow: restock
ledger.record(2, -500)   # Outflow: sale
ledger.record(3, 300)    # Inflow: restock
ledger.record(4, -200)   # Outflow: damage

# Query net movement (inflow - outflow)
print(ledger.net_total(1, 4))    # Output: 600

# Query gross movement (|inflow| + |outflow|)
print(ledger.gross_total(1, 4))  # Output: 2000
```

## API Reference

### InventoryStockTracker

#### Constructor
```python
InventoryStockTracker(num_products, initial_changes=None)
```
- **num_products**: Number of products (1-indexed, must be ≥ 1)
- **initial_changes**: Optional list of initial values (0-indexed list)
- **Time**: O(n) if initial_changes provided, O(1) otherwise

#### Methods

**add_change(product_index, delta)** - O(log n)
- Add delta to product's change value (delta can be negative)

**set_change(product_index, new_value)** - O(log n)
- Set product's change value to new_value (overwrite)

**get_change(product_index)** - O(1)
- Get current change value at product index

**prefix_total(product_index)** - O(log n)
- Sum of changes from product 1 to product_index (index 0 returns 0)

**range_total(left, right)** - O(log n)
- Sum of changes from product left to product right (inclusive)

**grand_total()** - O(log n)
- Sum of all changes across all products

### MovementLedger

#### Constructor
```python
MovementLedger(num_products)
```
- **num_products**: Number of products (must be ≥ 1)

#### Methods

**record(product_index, delta)** - O(log n)
- Record a stock change (positive = inflow, negative = outflow)

**net_total(left, right)** - O(log n)
- Calculate net movement (inflow - outflow)

**gross_total(left, right)** - O(log n)
- Calculate gross movement (|inflow| + |outflow|)

## Error Handling

The implementation provides robust validation:

- **IndexError**: Out-of-range product indices
- **ValueError**: Invalid parameters (e.g., num_products < 1, left > right)
- **TypeError**: Non-integer parameters or boolean values

Failed updates do not change state - the tracker remains consistent even after errors.

```python
tracker = InventoryStockTracker(5)

try:
    tracker.add_change(10, 5)  # IndexError: out of range
except IndexError as e:
    print(e)  # State unchanged

try:
    tracker.range_total(3, 1)  # ValueError: left > right
except ValueError as e:
    print(e)
```

## Testing

The test suite includes 26 comprehensive test cases:

### Test Coverage

1. **Normal Operations** (3 tests)
   - Worked example validation
   - Set/get operations
   - Bulk build vs incremental updates

2. **Boundary Cases** (7 tests)
   - Single product (n=1)
   - Equal range (left == right)
   - First and last products
   - Various sizes (1, 2, 7, 8, 9, 15, 16, 17, 100)
   - Zero delta
   - Prefix index 0

3. **Negative Adjustments** (4 tests)
   - All negative values
   - Negative totals
   - Cancelling updates
   - Very large values (10^9)

4. **Invalid Input** (4 tests)
   - Out-of-range indices
   - Invalid types (strings, floats, booleans)
   - Invalid ranges
   - State preservation on errors

5. **Randomized Testing** (2 tests)
   - 300 scenarios (n ≤ 64, 300 ops each)
   - Large scenario (n=1000, 20,000 ops)

6. **Large-Scale Performance** (1 test)
   - n=200,000 with 200,000 updates
   - 50 spot-check queries against naive implementation

7. **MovementLedger** (4 tests)
   - Net vs gross calculations
   - Mixed movements
   - All outflow
   - Zero deltas

### Running Tests

```bash
# Using pytest (recommended)
python3 -m pytest test_fenwick_tree.py -v

# Using unittest
python3 test_fenwick_tree.py

# Run specific test
python3 -m pytest test_fenwick_tree.py::TestInventoryStockTracker::test_worked_example -v
```

## Performance Benchmarks

The demo includes performance comparisons:

```bash
python3 demo.py
```

**Sample Results:**

| N (products) | Operations | Fenwick (μs/op) | Naive (μs/op) | Speedup |
|-------------|-----------|----------------|---------------|---------|
| 1,000 | 100,000 | 1.027 | 0.369 | 0.4x |
| 100,000 | 100,000 | 1.569 | (too slow) | - |
| 1,000,000 | 100,000 | 1.864 | (too slow) | - |

**Key Insights:**
- For small n, naive array can be faster due to cache locality
- For n > 10,000, Fenwick Tree dramatically outperforms naive array
- Fenwick Tree maintains consistent O(log n) performance regardless of n
- With 1 million products, queries remain sub-microsecond

## Interactive Mode

```bash
python3 demo.py --interactive
```

**Available Commands:**
```
> new 5              # Create tracker with 5 products
> add 1 10           # Add 10 to product 1
> add 3 -5           # Add -5 to product 3
> set 2 100          # Set product 2 to 100
> query 1 3          # Query range [1, 3]
> prefix 2           # Query prefix sum up to 2
> total              # Query grand total
> quit               # Exit
```

## Time and Space Complexity

### Time Complexity

| Operation | Complexity | Explanation |
|-----------|-----------|-------------|
| Initialization (empty) | O(1) | Allocate arrays |
| Initialization (bulk) | O(n) | Build tree using parent relationships |
| add_change | O(log n) | Traverse tree upward |
| set_change | O(log n) | Internally uses add_change |
| get_change | O(1) | Direct array access |
| prefix_total | O(log n) | Traverse tree downward |
| range_total | O(log n) | Two prefix_total calls |
| grand_total | O(log n) | One prefix_total call |

### Space Complexity

- **InventoryStockTracker**: O(n) - Two arrays (tree + shadow)
- **MovementLedger**: O(n) - Two trackers (inflow + outflow)

## Limitations

1. **Invertible Operations Only**: Only supports operations that can be reversed (addition/subtraction). Cannot efficiently handle min/max queries without modification.

2. **Fixed Size**: Size must be known at initialization. Dynamic resizing would require O(n) reconstruction.

3. **No Efficient Range Updates**: Updating an entire range requires O(k log n) for k elements. A second Fenwick Tree or segment tree would be needed for O(log n) range updates.

4. **In-Memory Only**: Current implementation stores all data in memory. For persistent storage, would need additional serialization logic.

5. **1-Indexed**: Uses 1-based indexing internally (mathematical convention). Users must adapt if using 0-based product IDs.

## Algorithm Explanation

### Fenwick Tree Structure

A Fenwick Tree uses binary representation to efficiently store partial sums:

```
Index (binary)  Responsible for      Example (n=8)
1   (0001)      [1, 1]               tree[1] = arr[1]
2   (0010)      [1, 2]               tree[2] = arr[1] + arr[2]
3   (0011)      [3, 3]               tree[3] = arr[3]
4   (0100)      [1, 4]               tree[4] = arr[1..4]
5   (0101)      [5, 5]               tree[5] = arr[5]
6   (0110)      [5, 6]               tree[6] = arr[5] + arr[6]
7   (0111)      [7, 7]               tree[7] = arr[7]
8   (1000)      [1, 8]               tree[8] = arr[1..8]
```

### Key Operations

**Update (add delta to index i):**
```python
while i <= n:
    tree[i] += delta
    i += i & -i  # Add lowest set bit (jump to parent)
```

**Query (prefix sum up to index i):**
```python
total = 0
while i > 0:
    total += tree[i]
    i -= i & -i  # Remove lowest set bit (jump to previous range)
```

**Range Query [l, r]:**
```python
return prefix_sum(r) - prefix_sum(l - 1)
```

The magic is in `i & -i`, which extracts the lowest set bit, allowing logarithmic traversal through the tree structure.

## Real-World Applications

This implementation can be adapted for:

1. **Inventory Management**: Track stock changes across warehouses
2. **Financial Systems**: Calculate account balance changes over time ranges
3. **Analytics**: Aggregate metrics with frequent updates and queries
4. **Game Development**: Leaderboard systems with score updates
5. **IoT Systems**: Sensor data aggregation with time-range queries

## Contributing

To extend this implementation:

1. Add 2D Fenwick Tree for matrix range queries
2. Implement range update with difference arrays
3. Add persistence layer for database storage
4. Create visualization of tree structure
5. Implement parallel query processing

## References

- **Original Paper**: Peter M. Fenwick, "A New Data Structure for Cumulative Frequency Tables" (1994)
- **Time Complexity**: All operations proven to be O(log n) in the worst case
- **Space Optimization**: Can be reduced to O(n/2) for read-only scenarios

## License

This implementation is provided for educational purposes as part of DSA Case Study No. 43.

---

**Author**: Aayush Kamble  
**Case Study**: No. 43 - Inventory Stock Change Tracker  
**Data Structure**: Fenwick Tree (Binary Indexed Tree)  
**Language**: Python 3
