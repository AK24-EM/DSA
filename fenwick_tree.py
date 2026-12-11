"""
Inventory Stock Change Tracker using Fenwick Tree (Binary Indexed Tree).

A Fenwick Tree efficiently maintains cumulative sums under point updates,
providing O(log n) updates and queries with O(n) space complexity.
"""


class InventoryStockTracker:
    """
    Track stock changes for products indexed 1 to n using a Fenwick Tree.
    
    Time Complexity:
        - add_change: O(log n)
        - set_change: O(log n)
        - get_change: O(1)
        - prefix_total: O(log n)
        - range_total: O(log n)
        - grand_total: O(log n)
        - Initialization: O(n) for bulk build, O(n log n) for empty tree
    
    Space Complexity: O(n)
    
    Limitations:
        - Supports only invertible operations (addition/subtraction)
        - Fixed size after initialization
        - No efficient range updates without additional tree structure
        - In-memory only
    """
    
    def __init__(self, num_products, initial_changes=None):
        """
        Initialize tracker for num_products products (1-indexed).
        
        Args:
            num_products: Number of products (must be >= 1)
            initial_changes: Optional list of initial change values (0-indexed list)
        
        Raises:
            ValueError: If num_products < 1
            TypeError: If num_products is not an integer or is a boolean
        
        Time: O(n) if initial_changes provided, O(1) otherwise
        """
        if isinstance(num_products, bool):
            raise TypeError("num_products must be an integer, not bool")
        if not isinstance(num_products, int):
            raise TypeError("num_products must be an integer")
        if num_products < 1:
            raise ValueError("num_products must be at least 1")
        
        self._num_products = num_products
        self._tree = [0] * (num_products + 1)  # 1-indexed, so size n+1
        self._shadow = [0] * (num_products + 1)  # Track actual values for set_change
        
        if initial_changes is not None:
            if len(initial_changes) != num_products:
                raise ValueError(f"initial_changes must have exactly {num_products} elements")
            self._build_tree(initial_changes)
    
    def _build_tree(self, changes):
        """
        Build Fenwick tree from initial changes in O(n) time.
        
        Uses the parent = i + (i & -i) relationship for efficient bulk construction.
        """
        # Copy changes to shadow array (convert 0-indexed list to 1-indexed)
        for i, value in enumerate(changes, start=1):
            self._shadow[i] = value
            self._tree[i] = value
        
        # Build tree in O(n) using parent relationships
        for i in range(1, self._num_products + 1):
            parent = i + (i & -i)  # Next index responsible for this range
            if parent <= self._num_products:
                self._tree[parent] += self._tree[i]
    
    def add_change(self, product_index, delta):
        """
        Add delta to the change at product_index.
        
        Args:
            product_index: Product index (1 to num_products)
            delta: Amount to add (can be negative)
        
        Raises:
            IndexError: If product_index is out of range
            TypeError: If inputs are not integers or are booleans
        
        Time: O(log n)
        """
        if isinstance(product_index, bool) or isinstance(delta, bool):
            raise TypeError("product_index and delta must be integers, not bool")
        if not isinstance(product_index, int) or not isinstance(delta, int):
            raise TypeError("product_index and delta must be integers")
        if product_index < 1 or product_index > self._num_products:
            raise IndexError(f"product_index must be between 1 and {self._num_products}")
        
        # Update shadow array
        self._shadow[product_index] += delta
        
        # Update Fenwick tree
        tree_index = product_index
        while tree_index <= self._num_products:
            self._tree[tree_index] += delta
            tree_index += tree_index & -tree_index  # Add lowest set bit
    
    def set_change(self, product_index, new_value):
        """
        Set the change at product_index to new_value (overwrite).
        
        Args:
            product_index: Product index (1 to num_products)
            new_value: New change value
        
        Raises:
            IndexError: If product_index is out of range
            TypeError: If inputs are not integers or are booleans
        
        Time: O(log n)
        """
        if isinstance(product_index, bool) or isinstance(new_value, bool):
            raise TypeError("product_index and new_value must be integers, not bool")
        if not isinstance(product_index, int) or not isinstance(new_value, int):
            raise TypeError("product_index and new_value must be integers")
        if product_index < 1 or product_index > self._num_products:
            raise IndexError(f"product_index must be between 1 and {self._num_products}")
        
        # Calculate the difference and use add_change
        old_value = self._shadow[product_index]
        delta = new_value - old_value
        self.add_change(product_index, delta)
    
    def get_change(self, product_index):
        """
        Get the current change value at product_index.
        
        Args:
            product_index: Product index (1 to num_products)
        
        Returns:
            Current change value at the index
        
        Raises:
            IndexError: If product_index is out of range
            TypeError: If product_index is not an integer or is a boolean
        
        Time: O(1)
        """
        if isinstance(product_index, bool):
            raise TypeError("product_index must be an integer, not bool")
        if not isinstance(product_index, int):
            raise TypeError("product_index must be an integer")
        if product_index < 1 or product_index > self._num_products:
            raise IndexError(f"product_index must be between 1 and {self._num_products}")
        
        return self._shadow[product_index]
    
    def prefix_total(self, product_index):
        """
        Calculate sum of changes from product 1 to product_index (inclusive).
        
        Args:
            product_index: Product index (0 to num_products, 0 returns 0)
        
        Returns:
            Sum of changes from 1 to product_index
        
        Raises:
            IndexError: If product_index is out of range
            TypeError: If product_index is not an integer or is a boolean
        
        Time: O(log n)
        """
        if isinstance(product_index, bool):
            raise TypeError("product_index must be an integer, not bool")
        if not isinstance(product_index, int):
            raise TypeError("product_index must be an integer")
        if product_index < 0 or product_index > self._num_products:
            raise IndexError(f"product_index must be between 0 and {self._num_products}")
        
        if product_index == 0:
            return 0
        
        total = 0
        tree_index = product_index
        while tree_index > 0:
            total += self._tree[tree_index]
            tree_index -= tree_index & -tree_index  # Remove lowest set bit
        
        return total
    
    def range_total(self, left, right):
        """
        Calculate sum of changes from product left to product right (inclusive).
        
        Args:
            left: Left boundary (1 to num_products)
            right: Right boundary (1 to num_products)
        
        Returns:
            Sum of changes from left to right
        
        Raises:
            IndexError: If left or right is out of range
            ValueError: If left > right
            TypeError: If inputs are not integers or are booleans
        
        Time: O(log n)
        """
        if isinstance(left, bool) or isinstance(right, bool):
            raise TypeError("left and right must be integers, not bool")
        if not isinstance(left, int) or not isinstance(right, int):
            raise TypeError("left and right must be integers")
        if left < 1 or left > self._num_products:
            raise IndexError(f"left must be between 1 and {self._num_products}")
        if right < 1 or right > self._num_products:
            raise IndexError(f"right must be between 1 and {self._num_products}")
        if left > right:
            raise ValueError("left must be <= right")
        
        return self.prefix_total(right) - self.prefix_total(left - 1)
    
    def grand_total(self):
        """
        Calculate total of all changes across all products.
        
        Returns:
            Sum of all changes
        
        Time: O(log n)
        """
        return self.prefix_total(self._num_products)


class MovementLedger:
    """
    Track both inflow and outflow separately to calculate net and gross totals.
    
    Separates positive movements (inflow) from negative movements (outflow)
    to provide both net movement and gross movement calculations.
    
    Time Complexity: Same as InventoryStockTracker for all operations
    Space Complexity: O(n) for two separate trackers
    """
    
    def __init__(self, num_products):
        """
        Initialize ledger for num_products products.
        
        Args:
            num_products: Number of products (must be >= 1)
        
        Raises:
            ValueError: If num_products < 1
            TypeError: If num_products is not an integer or is a boolean
        """
        self._inflow = InventoryStockTracker(num_products)
        self._outflow = InventoryStockTracker(num_products)
    
    def record(self, product_index, delta):
        """
        Record a stock change, separating into inflow or outflow.
        
        Args:
            product_index: Product index (1 to num_products)
            delta: Change amount (positive for inflow, negative for outflow)
        
        Raises:
            IndexError: If product_index is out of range
            TypeError: If inputs are not integers or are booleans
        
        Time: O(log n)
        """
        if delta >= 0:
            self._inflow.add_change(product_index, delta)
        else:
            self._outflow.add_change(product_index, -delta)  # Store as positive
    
    def net_total(self, left, right):
        """
        Calculate net movement (inflow - outflow) for range [left, right].
        
        Args:
            left: Left boundary (1 to num_products)
            right: Right boundary (1 to num_products)
        
        Returns:
            Net movement (inflow - outflow)
        
        Time: O(log n)
        """
        inflow_sum = self._inflow.range_total(left, right)
        outflow_sum = self._outflow.range_total(left, right)
        return inflow_sum - outflow_sum
    
    def gross_total(self, left, right):
        """
        Calculate gross movement (|inflow| + |outflow|) for range [left, right].
        
        Args:
            left: Left boundary (1 to num_products)
            right: Right boundary (1 to num_products)
        
        Returns:
            Gross movement (absolute sum of all movements)
        
        Time: O(log n)
        """
        inflow_sum = self._inflow.range_total(left, right)
        outflow_sum = self._outflow.range_total(left, right)
        return inflow_sum + outflow_sum
