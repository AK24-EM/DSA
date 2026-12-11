Build "Inventory Stock Change Tracker" (Case Study 43) in Python 3, using a
Fenwick Tree (Binary Indexed Tree). Standard library only.

PROBLEM
A warehouse records stock changes by product index (1..n) and must quickly
calculate the total stock movement over any index interval. Changes can be
positive (restocks) or negative (sales, damage).

FILES
1. fenwick_tree.py
2. test_fenwick_tree.py (unittest)
3. demo.py (command-line demo)

fenwick_tree.py
- Class InventoryStockTracker(num_products, initial_changes=None), 1-indexed:
  - add_change(product_index, delta): point update, delta may be negative, O(log n)
  - set_change(product_index, new_value): overwrite, using a shadow array
  - get_change(product_index)
  - prefix_total(product_index): sum of products 1..i; index 0 returns 0
  - range_total(left, right): prefix_total(right) - prefix_total(left - 1)
  - grand_total()
  - O(n) build from an initial list (parent = i + (i & -i))
- Validation: IndexError for out-of-range indices, ValueError for
  left > right or num_products < 1, TypeError for non-integers (reject bools).
  A failed update must not change state.
- Class MovementLedger(num_products): two trackers (inflow, outflow) giving
  record(i, delta), net_total(l, r) and gross_total(l, r).
- Use meaningful names (product_index, delta, tree_index, etc.) and a short
  docstring on each method. Document time and space complexity.

test_fenwick_tree.py
- Normal: worked example (n=5: add(1,+10), add(3,+5), add(3,-2) ->
  range(1,3)=13, range(2,3)=3, add(5,-4) -> range(1,5)=9), set/get, O(n) build
  equals incremental updates.
- Boundary: n=1, l=r, first and last product, sizes 1,2,7,8,9,15,16,17,100,
  zero delta, prefix 0.
- Negative adjustments: negative totals, cancelling updates, very large values.
- Invalid input: all error types above.
- Randomized: 300 random scenarios (n up to 64, 300 ops each, fixed seed)
  compared against a naive array, plus one n=1000 / 20,000-op scenario.
- Large: n=200,000 with 200,000 updates, spot-check 50 queries vs naive.
- MovementLedger: net vs gross.

demo.py
- Prints the worked example, an edge-case section (caught errors printed),
  and a benchmark table for n = 1,000 / 100,000 / 1,000,000: Fenwick runs
  100,000 mixed ops, naive array runs a smaller sample, show microseconds per
  operation, speedup, and whether results match.
- --interactive mode reading stdin commands: new n, add i d, set i v,
  query l r, prefix i, total, quit. Errors print as "error: ...".

DELIVERABLES CHECKLIST
Problem analysis, working code, I/O examples and tests, time/space complexity
with limitations (invertible operations only, fixed size, no range updates
without a second tree, in-memory only), and a short demonstration.