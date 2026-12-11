"""
Demonstration of Inventory Stock Change Tracker.

Shows worked example, edge cases, and performance benchmarks comparing
Fenwick Tree to naive array implementation.
"""

import sys
import time
import random
from fenwick_tree import InventoryStockTracker, MovementLedger


def print_section(title):
    """Print a section header."""
    print(f"\n{'=' * 70}")
    print(f"  {title}")
    print('=' * 70)


def demonstrate_worked_example():
    """Demonstrate the worked example from requirements."""
    print_section("Worked Example: Stock Changes")
    
    tracker = InventoryStockTracker(5)
    print("Initialized tracker for 5 products\n")
    
    print("Operation: add_change(1, +10)")
    tracker.add_change(1, 10)
    print(f"  Product 1 change: {tracker.get_change(1)}")
    
    print("\nOperation: add_change(3, +5)")
    tracker.add_change(3, 5)
    print(f"  Product 3 change: {tracker.get_change(3)}")
    
    print("\nOperation: add_change(3, -2)")
    tracker.add_change(3, -2)
    print(f"  Product 3 change: {tracker.get_change(3)}")
    
    print("\nQuery: range_total(1, 3)")
    result = tracker.range_total(1, 3)
    print(f"  Total from products 1-3: {result}")
    
    print("\nQuery: range_total(2, 3)")
    result = tracker.range_total(2, 3)
    print(f"  Total from products 2-3: {result}")
    
    print("\nOperation: add_change(5, -4)")
    tracker.add_change(5, -4)
    print(f"  Product 5 change: {tracker.get_change(5)}")
    
    print("\nQuery: range_total(1, 5)")
    result = tracker.range_total(1, 5)
    print(f"  Total from products 1-5: {result}")
    
    print("\nQuery: grand_total()")
    result = tracker.grand_total()
    print(f"  Grand total (all products): {result}")


def demonstrate_edge_cases():
    """Demonstrate edge cases and error handling."""
    print_section("Edge Cases and Error Handling")
    
    # Single product
    print("\n1. Single product (n=1):")
    tracker = InventoryStockTracker(1)
    tracker.add_change(1, 42)
    print(f"   add_change(1, 42) -> range_total(1, 1) = {tracker.range_total(1, 1)}")
    
    # Zero prefix
    print("\n2. Zero prefix:")
    tracker = InventoryStockTracker(5)
    print(f"   prefix_total(0) = {tracker.prefix_total(0)}")
    
    # Negative totals
    print("\n3. Negative totals:")
    tracker = InventoryStockTracker(3)
    tracker.add_change(1, 50)
    tracker.add_change(2, -100)
    print(f"   Products [50, -100, 0] -> range_total(1, 2) = {tracker.range_total(1, 2)}")
    
    # Cancelling changes
    print("\n4. Cancelling changes:")
    tracker = InventoryStockTracker(2)
    tracker.add_change(1, 100)
    tracker.add_change(1, -100)
    print(f"   add_change(1, 100) then add_change(1, -100) -> get_change(1) = {tracker.get_change(1)}")
    
    # Set vs Add
    print("\n5. Set vs Add:")
    tracker = InventoryStockTracker(3)
    tracker.add_change(2, 10)
    print(f"   add_change(2, 10) -> get_change(2) = {tracker.get_change(2)}")
    tracker.set_change(2, 50)
    print(f"   set_change(2, 50) -> get_change(2) = {tracker.get_change(2)}")
    
    # Bulk build
    print("\n6. Bulk initialization:")
    initial = [5, -3, 10, 0, -7]
    tracker = InventoryStockTracker(5, initial_changes=initial)
    print(f"   Initial changes: {initial}")
    print(f"   grand_total() = {tracker.grand_total()}")
    
    # Error cases
    print("\n7. Error handling:")
    tracker = InventoryStockTracker(5)
    
    errors = [
        ("Out of range index", lambda: tracker.add_change(10, 5)),
        ("Negative index", lambda: tracker.get_change(-1)),
        ("Left > right", lambda: tracker.range_total(3, 1)),
        ("Non-integer type", lambda: tracker.add_change("2", 10)),
        ("Boolean type", lambda: tracker.add_change(True, 10)),
    ]
    
    for desc, func in errors:
        try:
            func()
            print(f"   {desc}: ERROR - should have raised exception")
        except (IndexError, ValueError, TypeError) as e:
            print(f"   {desc}: Caught {type(e).__name__}")


def demonstrate_movement_ledger():
    """Demonstrate MovementLedger with net vs gross totals."""
    print_section("Movement Ledger: Net vs Gross Totals")
    
    ledger = MovementLedger(10)
    
    print("\nRecording movements:")
    movements = [
        (1, 1000, "restock"),
        (2, 500, "restock"),
        (3, -300, "sale"),
        (4, -150, "damage"),
        (5, 800, "restock"),
        (6, -200, "sale"),
    ]
    
    for idx, delta, desc in movements:
        ledger.record(idx, delta)
        print(f"   Product {idx}: {delta:+5d} ({desc})")
    
    print("\nQuery results:")
    left, right = 1, 6
    net = ledger.net_total(left, right)
    gross = ledger.gross_total(left, right)
    
    print(f"   Net total  (products {left}-{right}): {net:+5d}  (inflow - outflow)")
    print(f"   Gross total (products {left}-{right}): {gross:5d}  (|inflow| + |outflow|)")


def benchmark_comparison(n, num_operations):
    """
    Benchmark Fenwick Tree vs naive array.
    
    Returns (fenwick_time_us, naive_time_us, results_match).
    """
    random.seed(42)
    
    # Generate random operations
    operations = []
    for _ in range(num_operations):
        op_type = random.choice(['add', 'query'])
        if op_type == 'add':
            idx = random.randint(1, n)
            delta = random.randint(-100, 100)
            operations.append(('add', idx, delta))
        else:
            left = random.randint(1, n)
            right = random.randint(left, min(left + 100, n))
            operations.append(('query', left, right))
    
    # Benchmark Fenwick Tree
    tracker = InventoryStockTracker(n)
    start = time.perf_counter()
    fenwick_results = []
    
    for op in operations:
        if op[0] == 'add':
            tracker.add_change(op[1], op[2])
        else:
            fenwick_results.append(tracker.range_total(op[1], op[2]))
    
    fenwick_time = time.perf_counter() - start
    
    # Benchmark naive array (sample if too large)
    naive_time = None
    results_match = True
    
    if n <= 10000:  # Only run naive for smaller sizes
        naive = [0] * (n + 1)
        start = time.perf_counter()
        naive_results = []
        
        for op in operations:
            if op[0] == 'add':
                naive[op[1]] += op[2]
            else:
                naive_results.append(sum(naive[op[1]:op[2]+1]))
        
        naive_time = time.perf_counter() - start
        results_match = fenwick_results == naive_results
    
    # Convert to microseconds per operation
    fenwick_us = (fenwick_time / num_operations) * 1_000_000
    naive_us = (naive_time / num_operations) * 1_000_000 if naive_time else None
    
    return fenwick_us, naive_us, results_match


def demonstrate_benchmarks():
    """Demonstrate performance benchmarks."""
    print_section("Performance Benchmarks")
    
    print("\nComparing Fenwick Tree vs Naive Array Implementation")
    print("Operations: Mix of updates and range queries\n")
    
    test_cases = [
        (1000, 100000),
        (100000, 100000),
        (1000000, 100000),
    ]
    
    print(f"{'N (products)':<15} {'Operations':<15} {'Fenwick (μs/op)':<20} {'Naive (μs/op)':<20} {'Speedup':<15} {'Match':<10}")
    print('-' * 110)
    
    for n, ops in test_cases:
        fenwick_us, naive_us, match = benchmark_comparison(n, ops)
        
        if naive_us:
            speedup = naive_us / fenwick_us
            print(f"{n:<15,} {ops:<15,} {fenwick_us:<20.3f} {naive_us:<20.3f} {speedup:<15.1f}x {'✓' if match else '✗':<10}")
        else:
            print(f"{n:<15,} {ops:<15,} {fenwick_us:<20.3f} {'(too slow)':<20} {'-':<15} {'✓' if match else '✗':<10}")
    
    print("\nNote: Naive array has O(n) query time, Fenwick tree has O(log n)")
    print("      Speedup increases dramatically with larger n")


def interactive_mode():
    """Interactive command-line mode."""
    print_section("Interactive Mode")
    print("\nCommands:")
    print("  new <n>          - Create new tracker with n products")
    print("  add <i> <delta>  - Add delta to product i")
    print("  set <i> <value>  - Set product i to value")
    print("  query <l> <r>    - Query range [l, r]")
    print("  prefix <i>       - Query prefix sum up to i")
    print("  total            - Query grand total")
    print("  quit             - Exit interactive mode")
    print()
    
    tracker = None
    
    while True:
        try:
            line = input("> ").strip()
            if not line:
                continue
            
            parts = line.split()
            cmd = parts[0].lower()
            
            if cmd == 'quit':
                print("Exiting interactive mode.")
                break
            
            elif cmd == 'new':
                if len(parts) != 2:
                    print("error: usage: new <n>")
                    continue
                n = int(parts[1])
                tracker = InventoryStockTracker(n)
                print(f"Created tracker for {n} products")
            
            elif cmd == 'add':
                if tracker is None:
                    print("error: create tracker first with 'new <n>'")
                    continue
                if len(parts) != 3:
                    print("error: usage: add <i> <delta>")
                    continue
                i, delta = int(parts[1]), int(parts[2])
                tracker.add_change(i, delta)
                print(f"Added {delta:+d} to product {i}")
            
            elif cmd == 'set':
                if tracker is None:
                    print("error: create tracker first with 'new <n>'")
                    continue
                if len(parts) != 3:
                    print("error: usage: set <i> <value>")
                    continue
                i, value = int(parts[1]), int(parts[2])
                tracker.set_change(i, value)
                print(f"Set product {i} to {value}")
            
            elif cmd == 'query':
                if tracker is None:
                    print("error: create tracker first with 'new <n>'")
                    continue
                if len(parts) != 3:
                    print("error: usage: query <l> <r>")
                    continue
                l, r = int(parts[1]), int(parts[2])
                result = tracker.range_total(l, r)
                print(f"range_total({l}, {r}) = {result}")
            
            elif cmd == 'prefix':
                if tracker is None:
                    print("error: create tracker first with 'new <n>'")
                    continue
                if len(parts) != 2:
                    print("error: usage: prefix <i>")
                    continue
                i = int(parts[1])
                result = tracker.prefix_total(i)
                print(f"prefix_total({i}) = {result}")
            
            elif cmd == 'total':
                if tracker is None:
                    print("error: create tracker first with 'new <n>'")
                    continue
                result = tracker.grand_total()
                print(f"grand_total() = {result}")
            
            else:
                print(f"error: unknown command '{cmd}'")
        
        except (ValueError, IndexError, TypeError) as e:
            print(f"error: {e}")
        except KeyboardInterrupt:
            print("\nExiting interactive mode.")
            break
        except EOFError:
            break


def main():
    """Main demonstration function."""
    if '--interactive' in sys.argv:
        interactive_mode()
    else:
        demonstrate_worked_example()
        demonstrate_edge_cases()
        demonstrate_movement_ledger()
        demonstrate_benchmarks()
        
        print("\n" + "=" * 70)
        print("Demo complete! Run with --interactive for interactive mode.")
        print("=" * 70 + "\n")


if __name__ == '__main__':
    main()
