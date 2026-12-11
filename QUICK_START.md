# Quick Start Guide

## Inventory Stock Change Tracker - Case Study 43

### 🚀 Get Started in 30 Seconds

```bash
# 1. Run all tests
python3 test_fenwick_tree.py

# 2. See the demo
python3 demo.py

# 3. Try interactive mode
python3 demo.py --interactive
```

---

## 📦 What's in the Box

| File | Purpose | Lines |
|------|---------|-------|
| `fenwick_tree.py` | Core implementation | 316 |
| `test_fenwick_tree.py` | 26 comprehensive tests | 454 |
| `demo.py` | Demo + benchmarks + interactive | 326 |
| `README.md` | Complete documentation | 450+ |
| `ALGORITHM_EXPLANATION.md` | Visual algorithm guide | 400+ |
| `PROJECT_SUMMARY.md` | Deliverables checklist | 300+ |

**Total: 1147 lines of code + 1220 lines of documentation**

---

## 💡 Basic Usage

### Create and Use Tracker

```python
from fenwick_tree import InventoryStockTracker

# Create tracker for 5 products
tracker = InventoryStockTracker(5)

# Record stock changes
tracker.add_change(1, 10)    # Product 1: +10 (restock)
tracker.add_change(3, -5)    # Product 3: -5 (sale)
tracker.add_change(5, 20)    # Product 5: +20 (restock)

# Query ranges
total_1_to_3 = tracker.range_total(1, 3)  # Sum products 1-3
grand_total = tracker.grand_total()        # Sum all products

# Get individual values
product_3 = tracker.get_change(3)  # Get product 3's change

# Set absolute values
tracker.set_change(2, 100)  # Set product 2 to exactly 100
```

### Initialize with Existing Data

```python
# O(n) bulk initialization
initial_data = [10, -5, 20, 0, 15]
tracker = InventoryStockTracker(5, initial_changes=initial_data)

print(tracker.grand_total())  # Output: 40
```

### Track Net vs Gross Movement

```python
from fenwick_tree import MovementLedger

ledger = MovementLedger(10)

# Record movements
ledger.record(1, 1000)   # Inflow
ledger.record(2, -500)   # Outflow
ledger.record(3, 300)    # Inflow

# Query
net = ledger.net_total(1, 3)      # 1000 - 500 + 300 = 800
gross = ledger.gross_total(1, 3)  # 1000 + 500 + 300 = 1800
```

---

## 🧪 Testing

```bash
# Run all 26 tests
python3 -m pytest test_fenwick_tree.py -v

# Run specific test
python3 -m pytest test_fenwick_tree.py::TestInventoryStockTracker::test_worked_example -v

# Using unittest
python3 test_fenwick_tree.py
```

**Test Coverage:**
- ✅ Normal operations (worked example, set/get, bulk build)
- ✅ Boundary cases (n=1, various sizes, edge values)
- ✅ Negative adjustments and large values
- ✅ Error handling (all exception types)
- ✅ Randomized testing (300 scenarios + large scenario)
- ✅ Performance testing (n=200k with 200k updates)
- ✅ MovementLedger functionality

**Result: 26/26 tests passing** ✓

---

## 🎮 Interactive Demo

```bash
python3 demo.py --interactive
```

**Available Commands:**
```
> new 5          # Create tracker with 5 products
> add 1 10       # Add 10 to product 1
> add 3 -5       # Subtract 5 from product 3
> set 2 100      # Set product 2 to 100
> query 1 3      # Query range [1, 3]
> prefix 2       # Query prefix sum up to 2
> total          # Query grand total
> quit           # Exit
```

**Example Session:**
```
> new 5
Created tracker for 5 products

> add 1 10
Added +10 to product 1

> add 3 5
Added +5 to product 3

> query 1 3
range_total(1, 3) = 15

> total
grand_total() = 15

> quit
Exiting interactive mode.
```

---

## ⚡ Performance

### Complexity

| Operation | Time | Space |
|-----------|------|-------|
| Initialization (bulk) | O(n) | O(n) |
| add_change | O(log n) | - |
| set_change | O(log n) | - |
| get_change | O(1) | - |
| prefix_total | O(log n) | - |
| range_total | O(log n) | - |
| grand_total | O(log n) | - |

### Benchmarks (from demo.py)

| Products | Operations | Fenwick (μs/op) | Speedup vs Naive |
|----------|-----------|----------------|------------------|
| 1,000 | 100,000 | 1.03 | 0.4x (slower) |
| 100,000 | 100,000 | 1.57 | ∞ (naive too slow) |
| 1,000,000 | 100,000 | 1.86 | ∞ (naive too slow) |

**Key Insight:** Fenwick Tree scales to millions of products efficiently!

---

## 🎯 API Cheat Sheet

### InventoryStockTracker

```python
# Constructor
tracker = InventoryStockTracker(num_products, initial_changes=None)

# Updates
tracker.add_change(product_index, delta)        # Add delta (can be negative)
tracker.set_change(product_index, new_value)    # Set to exact value

# Queries
tracker.get_change(product_index)               # Get single value - O(1)
tracker.prefix_total(product_index)             # Sum [1..i] - O(log n)
tracker.range_total(left, right)                # Sum [L..R] - O(log n)
tracker.grand_total()                           # Sum all - O(log n)
```

### MovementLedger

```python
# Constructor
ledger = MovementLedger(num_products)

# Operations
ledger.record(product_index, delta)             # Record movement
ledger.net_total(left, right)                   # Inflow - Outflow
ledger.gross_total(left, right)                 # |Inflow| + |Outflow|
```

---

## ⚠️ Error Handling

### Valid Usage

```python
tracker = InventoryStockTracker(5)

# Valid operations
tracker.add_change(1, 10)       # ✓ Index in range [1, 5]
tracker.add_change(3, -5)       # ✓ Negative deltas allowed
tracker.range_total(1, 5)       # ✓ left <= right
tracker.prefix_total(0)         # ✓ Returns 0
```

### Invalid Usage (Raises Exceptions)

```python
# IndexError: Out of range
tracker.add_change(0, 10)       # ✗ Index must be >= 1
tracker.add_change(6, 10)       # ✗ Index must be <= n

# ValueError: Invalid parameters
InventoryStockTracker(0)        # ✗ num_products must be >= 1
tracker.range_total(3, 1)       # ✗ left must be <= right

# TypeError: Wrong type
tracker.add_change("1", 10)     # ✗ Must be int, not str
tracker.add_change(1.5, 10)     # ✗ Must be int, not float
tracker.add_change(True, 10)    # ✗ Must be int, not bool
```

---

## 📚 Documentation Guide

| Document | When to Read |
|----------|-------------|
| `QUICK_START.md` (this file) | First time using the code |
| `README.md` | Complete reference and examples |
| `ALGORITHM_EXPLANATION.md` | Understanding how it works |
| `PROJECT_SUMMARY.md` | Deliverables and test results |
| `problem.md` | Original problem statement |
| `idea.md` | Implementation requirements |

---

## 🔥 Common Use Cases

### 1. Warehouse Inventory

```python
tracker = InventoryStockTracker(1000)  # 1000 products

# Daily operations
tracker.add_change(42, 100)    # Restock product 42
tracker.add_change(100, -5)    # Sell 5 units of product 100

# Manager queries
warehouse_a = tracker.range_total(1, 500)    # Products 1-500
warehouse_b = tracker.range_total(501, 1000) # Products 501-1000
```

### 2. Financial Transactions

```python
tracker = InventoryStockTracker(365)  # Days in year

# Record daily changes
tracker.add_change(100, 5000)   # Day 100: +$5000
tracker.add_change(150, -2000)  # Day 150: -$2000

# Query quarters
q1 = tracker.range_total(1, 90)      # Jan-Mar
q2 = tracker.range_total(91, 181)    # Apr-Jun
ytd = tracker.range_total(1, 200)    # Year to day 200
```

### 3. Game Leaderboard

```python
tracker = InventoryStockTracker(10000)  # 10k players

# Score updates
tracker.set_change(player_id, new_score)

# Rankings
top_100 = tracker.range_total(1, 100)
region_total = tracker.range_total(1000, 2000)
```

---

## 🚨 Quick Troubleshooting

### "IndexError: product_index must be between 1 and N"
- **Cause:** Using 0-based indexing
- **Fix:** Use indices 1 to N (not 0 to N-1)

### "ValueError: left must be <= right"
- **Cause:** Swapped left and right in range_total
- **Fix:** Ensure left ≤ right

### "TypeError: must be integers, not bool"
- **Cause:** Passing True/False instead of 1/0
- **Fix:** Use explicit integers: `1` instead of `True`

### Results don't match expected
- **Cause:** Confusion between add_change and set_change
- **Fix:** Use `add_change(i, delta)` to add, `set_change(i, value)` to overwrite

---

## 🎓 Learning Path

1. **Start Here:** Read `QUICK_START.md` (this file)
2. **Run Demo:** `python3 demo.py` to see it in action
3. **Try Code:** Copy examples above and modify them
4. **Read Algorithm:** Study `ALGORITHM_EXPLANATION.md` for depth
5. **Full Reference:** Check `README.md` for complete API
6. **Run Tests:** `python3 test_fenwick_tree.py` to verify

---

## 📊 Project Stats

- **Implementation:** 316 lines (fenwick_tree.py)
- **Tests:** 454 lines, 26 test cases, 100% passing
- **Demo:** 326 lines with benchmarks and interactive mode
- **Documentation:** 1200+ lines across 4 markdown files
- **Dependencies:** Python 3 standard library only
- **Coverage:** All requirements from Case Study 43 met

---

## ✅ Verification Checklist

Before presenting:
- [ ] Run `python3 test_fenwick_tree.py` → All 26 tests pass
- [ ] Run `python3 demo.py` → See all examples work
- [ ] Try `python3 demo.py --interactive` → Test commands
- [ ] Read `README.md` → Understand full API
- [ ] Review `ALGORITHM_EXPLANATION.md` → Know how it works
- [ ] Check `PROJECT_SUMMARY.md` → Verify all deliverables

---

## 🎤 Presentation Tips

### Demo Flow (5 minutes)
1. **Show problem** (30 sec): Explain warehouse tracking need
2. **Run worked example** (1 min): `python3 demo.py` first section
3. **Interactive demo** (2 min): Live audience participation
4. **Performance results** (1 min): Show benchmark table
5. **Code walkthrough** (30 sec): Highlight key algorithms

### Key Points to Emphasize
- O(log n) for both updates and queries (vs O(n) naive)
- Simple implementation with powerful performance
- Comprehensive testing (26 tests, all passing)
- Real-world applications (inventory, finance, analytics)

---

## 🔗 Quick Links

- **GitHub:** (Add your repository link)
- **Documentation:** See README.md
- **Algorithm Details:** See ALGORITHM_EXPLANATION.md
- **Test Results:** See PROJECT_SUMMARY.md

---

**Ready to use! All tests passing, all requirements met.** 🎉

For questions or issues, refer to the comprehensive `README.md` or `ALGORITHM_EXPLANATION.md`.
