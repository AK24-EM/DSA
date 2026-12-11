"""
Unit tests for Inventory Stock Change Tracker.

Tests cover normal operations, boundary cases, negative adjustments,
invalid inputs, randomized scenarios, and large-scale performance.
"""

import unittest
import random
from fenwick_tree import InventoryStockTracker, MovementLedger


class TestInventoryStockTracker(unittest.TestCase):
    """Test suite for InventoryStockTracker class."""
    
    def test_worked_example(self):
        """Test the worked example from requirements."""
        tracker = InventoryStockTracker(5)
        
        # add(1, +10)
        tracker.add_change(1, 10)
        self.assertEqual(tracker.get_change(1), 10)
        
        # add(3, +5)
        tracker.add_change(3, 5)
        self.assertEqual(tracker.get_change(3), 5)
        
        # add(3, -2)
        tracker.add_change(3, -2)
        self.assertEqual(tracker.get_change(3), 3)
        
        # range(1, 3) = 10 + 0 + 3 = 13
        self.assertEqual(tracker.range_total(1, 3), 13)
        
        # range(2, 3) = 0 + 3 = 3
        self.assertEqual(tracker.range_total(2, 3), 3)
        
        # add(5, -4)
        tracker.add_change(5, -4)
        self.assertEqual(tracker.get_change(5), -4)
        
        # range(1, 5) = 10 + 0 + 3 + 0 + (-4) = 9
        self.assertEqual(tracker.range_total(1, 5), 9)
    
    def test_set_and_get(self):
        """Test set_change and get_change operations."""
        tracker = InventoryStockTracker(5)
        
        # Set initial values
        tracker.set_change(1, 10)
        tracker.set_change(3, 5)
        tracker.set_change(5, -3)
        
        self.assertEqual(tracker.get_change(1), 10)
        self.assertEqual(tracker.get_change(2), 0)
        self.assertEqual(tracker.get_change(3), 5)
        self.assertEqual(tracker.get_change(4), 0)
        self.assertEqual(tracker.get_change(5), -3)
        
        # Overwrite existing value
        tracker.set_change(3, 20)
        self.assertEqual(tracker.get_change(3), 20)
        self.assertEqual(tracker.range_total(1, 5), 10 + 20 - 3)
        
        # Set to zero
        tracker.set_change(1, 0)
        self.assertEqual(tracker.get_change(1), 0)
        self.assertEqual(tracker.range_total(1, 5), 20 - 3)
    
    def test_bulk_build_vs_incremental(self):
        """Test that O(n) bulk build equals incremental updates."""
        changes = [5, -3, 10, 0, -7, 15, 2]
        
        # Build with initial_changes
        tracker_bulk = InventoryStockTracker(7, initial_changes=changes)
        
        # Build incrementally
        tracker_incremental = InventoryStockTracker(7)
        for i, change in enumerate(changes, start=1):
            tracker_incremental.add_change(i, change)
        
        # Compare all prefix totals
        for i in range(1, 8):
            self.assertEqual(
                tracker_bulk.prefix_total(i),
                tracker_incremental.prefix_total(i),
                f"Mismatch at index {i}"
            )
        
        # Compare all individual values
        for i in range(1, 8):
            self.assertEqual(
                tracker_bulk.get_change(i),
                tracker_incremental.get_change(i),
                f"Value mismatch at index {i}"
            )
    
    def test_boundary_single_product(self):
        """Test with n=1."""
        tracker = InventoryStockTracker(1)
        
        tracker.add_change(1, 42)
        self.assertEqual(tracker.get_change(1), 42)
        self.assertEqual(tracker.prefix_total(1), 42)
        self.assertEqual(tracker.range_total(1, 1), 42)
        self.assertEqual(tracker.grand_total(), 42)
        
        tracker.add_change(1, -10)
        self.assertEqual(tracker.get_change(1), 32)
        self.assertEqual(tracker.range_total(1, 1), 32)
    
    def test_boundary_equal_range(self):
        """Test range queries where left == right."""
        tracker = InventoryStockTracker(5)
        tracker.add_change(3, 15)
        
        for i in range(1, 6):
            expected = tracker.get_change(i)
            self.assertEqual(tracker.range_total(i, i), expected)
    
    def test_boundary_first_and_last(self):
        """Test operations on first and last products."""
        tracker = InventoryStockTracker(10)
        
        # First product
        tracker.add_change(1, 100)
        self.assertEqual(tracker.range_total(1, 1), 100)
        self.assertEqual(tracker.prefix_total(1), 100)
        
        # Last product
        tracker.add_change(10, 50)
        self.assertEqual(tracker.range_total(10, 10), 50)
        self.assertEqual(tracker.range_total(1, 10), 150)
        self.assertEqual(tracker.grand_total(), 150)
    
    def test_boundary_various_sizes(self):
        """Test with sizes 1, 2, 7, 8, 9, 15, 16, 17, 100."""
        sizes = [1, 2, 7, 8, 9, 15, 16, 17, 100]
        
        for n in sizes:
            tracker = InventoryStockTracker(n)
            
            # Add changes at first, middle, and last
            tracker.add_change(1, 10)
            if n > 1:
                tracker.add_change(n // 2, 20)
                tracker.add_change(n, 30)
                expected = 60
            else:
                expected = 10
            
            self.assertEqual(tracker.grand_total(), expected, f"Failed for n={n}")
    
    def test_boundary_zero_delta(self):
        """Test adding zero delta."""
        tracker = InventoryStockTracker(5)
        tracker.add_change(3, 10)
        
        tracker.add_change(3, 0)
        self.assertEqual(tracker.get_change(3), 10)
        
        tracker.set_change(3, 10)  # Set to same value
        self.assertEqual(tracker.get_change(3), 10)
    
    def test_boundary_prefix_zero(self):
        """Test that prefix_total(0) returns 0."""
        tracker = InventoryStockTracker(5)
        tracker.add_change(1, 100)
        
        self.assertEqual(tracker.prefix_total(0), 0)
    
    def test_negative_adjustments(self):
        """Test negative change values and totals."""
        tracker = InventoryStockTracker(5)
        
        # All negative
        for i in range(1, 6):
            tracker.add_change(i, -10)
        
        self.assertEqual(tracker.grand_total(), -50)
        self.assertEqual(tracker.range_total(2, 4), -30)
    
    def test_negative_total_result(self):
        """Test that range totals can be negative."""
        tracker = InventoryStockTracker(5)
        tracker.add_change(1, 100)
        tracker.add_change(2, -150)
        
        self.assertEqual(tracker.range_total(1, 2), -50)
        self.assertEqual(tracker.prefix_total(2), -50)
    
    def test_cancelling_updates(self):
        """Test that opposite changes cancel out."""
        tracker = InventoryStockTracker(3)
        
        tracker.add_change(2, 100)
        self.assertEqual(tracker.get_change(2), 100)
        
        tracker.add_change(2, -100)
        self.assertEqual(tracker.get_change(2), 0)
        self.assertEqual(tracker.grand_total(), 0)
    
    def test_very_large_values(self):
        """Test with very large positive and negative values."""
        tracker = InventoryStockTracker(3)
        
        large_val = 10**9
        tracker.add_change(1, large_val)
        tracker.add_change(2, -large_val)
        tracker.add_change(3, large_val // 2)
        
        self.assertEqual(tracker.get_change(1), large_val)
        self.assertEqual(tracker.get_change(2), -large_val)
        self.assertEqual(tracker.grand_total(), large_val // 2)
    
    def test_invalid_num_products_too_small(self):
        """Test ValueError for num_products < 1."""
        with self.assertRaises(ValueError):
            InventoryStockTracker(0)
        
        with self.assertRaises(ValueError):
            InventoryStockTracker(-5)
    
    def test_invalid_num_products_type(self):
        """Test TypeError for non-integer num_products."""
        with self.assertRaises(TypeError):
            InventoryStockTracker("5")
        
        with self.assertRaises(TypeError):
            InventoryStockTracker(5.5)
        
        with self.assertRaises(TypeError):
            InventoryStockTracker(True)
    
    def test_invalid_index_out_of_range(self):
        """Test IndexError for out-of-range indices."""
        tracker = InventoryStockTracker(5)
        
        with self.assertRaises(IndexError):
            tracker.add_change(0, 10)
        
        with self.assertRaises(IndexError):
            tracker.add_change(6, 10)
        
        with self.assertRaises(IndexError):
            tracker.get_change(-1)
        
        with self.assertRaises(IndexError):
            tracker.set_change(10, 5)
        
        with self.assertRaises(IndexError):
            tracker.prefix_total(-1)
        
        with self.assertRaises(IndexError):
            tracker.prefix_total(6)
    
    def test_invalid_range_left_greater_than_right(self):
        """Test ValueError for left > right in range_total."""
        tracker = InventoryStockTracker(5)
        
        with self.assertRaises(ValueError):
            tracker.range_total(3, 2)
        
        with self.assertRaises(ValueError):
            tracker.range_total(5, 1)
    
    def test_invalid_parameter_types(self):
        """Test TypeError for non-integer parameters."""
        tracker = InventoryStockTracker(5)
        
        # add_change
        with self.assertRaises(TypeError):
            tracker.add_change("1", 10)
        
        with self.assertRaises(TypeError):
            tracker.add_change(1, "10")
        
        with self.assertRaises(TypeError):
            tracker.add_change(True, 10)
        
        with self.assertRaises(TypeError):
            tracker.add_change(1, False)
        
        # set_change
        with self.assertRaises(TypeError):
            tracker.set_change(1.5, 10)
        
        # range_total
        with self.assertRaises(TypeError):
            tracker.range_total(1, 3.5)
    
    def test_failed_update_no_state_change(self):
        """Test that failed updates don't change state."""
        tracker = InventoryStockTracker(5)
        tracker.add_change(3, 100)
        
        # Try invalid update
        try:
            tracker.add_change(10, 50)
        except IndexError:
            pass
        
        # State should be unchanged
        self.assertEqual(tracker.get_change(3), 100)
        self.assertEqual(tracker.grand_total(), 100)
        
        # Try another invalid update
        try:
            tracker.set_change("2", 25)
        except TypeError:
            pass
        
        # State should still be unchanged
        self.assertEqual(tracker.get_change(3), 100)
        self.assertEqual(tracker.grand_total(), 100)
    
    def test_randomized_scenarios(self):
        """Test 300 random scenarios against naive array implementation."""
        random.seed(42)  # Fixed seed for reproducibility
        
        for scenario in range(300):
            n = random.randint(1, 64)
            tracker = InventoryStockTracker(n)
            naive = [0] * (n + 1)  # 1-indexed
            
            # Perform 300 random operations
            for _ in range(300):
                op = random.choice(['add', 'set', 'query'])
                
                if op == 'add':
                    idx = random.randint(1, n)
                    delta = random.randint(-1000, 1000)
                    tracker.add_change(idx, delta)
                    naive[idx] += delta
                
                elif op == 'set':
                    idx = random.randint(1, n)
                    value = random.randint(-1000, 1000)
                    tracker.set_change(idx, value)
                    naive[idx] = value
                
                elif op == 'query':
                    left = random.randint(1, n)
                    right = random.randint(left, n)
                    
                    # Compare results
                    fenwick_result = tracker.range_total(left, right)
                    naive_result = sum(naive[left:right+1])
                    
                    self.assertEqual(
                        fenwick_result,
                        naive_result,
                        f"Scenario {scenario}, range [{left}, {right}]"
                    )
    
    def test_randomized_large_scenario(self):
        """Test one large scenario: n=1000 with 20,000 operations."""
        random.seed(123)
        n = 1000
        
        tracker = InventoryStockTracker(n)
        naive = [0] * (n + 1)
        
        for _ in range(20000):
            op = random.choice(['add', 'set', 'query'])
            
            if op == 'add':
                idx = random.randint(1, n)
                delta = random.randint(-10000, 10000)
                tracker.add_change(idx, delta)
                naive[idx] += delta
            
            elif op == 'set':
                idx = random.randint(1, n)
                value = random.randint(-10000, 10000)
                tracker.set_change(idx, value)
                naive[idx] = value
            
            elif op == 'query':
                left = random.randint(1, n)
                right = random.randint(left, n)
                
                fenwick_result = tracker.range_total(left, right)
                naive_result = sum(naive[left:right+1])
                
                self.assertEqual(fenwick_result, naive_result)
    
    def test_large_scale_performance(self):
        """Test n=200,000 with 200,000 updates and 50 spot-check queries."""
        random.seed(999)
        n = 200000
        
        tracker = InventoryStockTracker(n)
        naive = [0] * (n + 1)
        
        # Perform 200,000 updates
        for _ in range(200000):
            idx = random.randint(1, n)
            delta = random.randint(-100, 100)
            tracker.add_change(idx, delta)
            naive[idx] += delta
        
        # Spot-check 50 random queries
        for _ in range(50):
            left = random.randint(1, n)
            right = random.randint(left, min(left + 1000, n))  # Keep range reasonable
            
            fenwick_result = tracker.range_total(left, right)
            naive_result = sum(naive[left:right+1])
            
            self.assertEqual(fenwick_result, naive_result)


class TestMovementLedger(unittest.TestCase):
    """Test suite for MovementLedger class."""
    
    def test_net_vs_gross_basic(self):
        """Test basic net and gross calculations."""
        ledger = MovementLedger(5)
        
        # Inflows
        ledger.record(1, 100)
        ledger.record(2, 50)
        
        # Outflows
        ledger.record(3, -30)
        ledger.record(4, -20)
        
        # Net: 100 + 50 - 30 - 20 = 100
        self.assertEqual(ledger.net_total(1, 4), 100)
        
        # Gross: 100 + 50 + 30 + 20 = 200
        self.assertEqual(ledger.gross_total(1, 4), 200)
    
    def test_net_vs_gross_mixed(self):
        """Test with mixed positive and negative changes."""
        ledger = MovementLedger(10)
        
        ledger.record(1, 1000)
        ledger.record(2, -500)
        ledger.record(3, 300)
        ledger.record(4, -200)
        ledger.record(5, 100)
        
        # Net: 1000 - 500 + 300 - 200 + 100 = 700
        self.assertEqual(ledger.net_total(1, 5), 700)
        
        # Gross: 1000 + 500 + 300 + 200 + 100 = 2100
        self.assertEqual(ledger.gross_total(1, 5), 2100)
    
    def test_net_vs_gross_all_outflow(self):
        """Test with only negative changes."""
        ledger = MovementLedger(5)
        
        ledger.record(1, -10)
        ledger.record(2, -20)
        ledger.record(3, -30)
        
        # Net: -10 - 20 - 30 = -60
        self.assertEqual(ledger.net_total(1, 3), -60)
        
        # Gross: 10 + 20 + 30 = 60
        self.assertEqual(ledger.gross_total(1, 3), 60)
    
    def test_net_vs_gross_zero_delta(self):
        """Test recording zero changes."""
        ledger = MovementLedger(3)
        
        ledger.record(1, 0)
        ledger.record(2, 100)
        ledger.record(3, 0)
        
        self.assertEqual(ledger.net_total(1, 3), 100)
        self.assertEqual(ledger.gross_total(1, 3), 100)


if __name__ == '__main__':
    unittest.main()
