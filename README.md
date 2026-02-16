# Top K Frequent Elements Project

This project demonstrates my understanding of fundamental data structures and algorithm design in Python, including **singly linked lists**, **hash maps with bucket chaining**, and a **frequency-based algorithm** to solve the *Top K Frequent Elements* problem.

## Features

1. **Custom Singly Linked List**
   - Implements basic operations: `put`, `get`, `remove`, `contains`, `values`, `items`, and `sum`.
   - Supports chaining inside buckets for hash collisions.

2. **Hash Map Implementation**
   - Uses an array of buckets, where each bucket is a linked list.
   - Handles collisions using **separate chaining**.
   - Provides efficient `put`, `get`, `remove`, and query operations.
   - Maintains insertion order for easy retrieval of items and values.

3. **Top K Frequent Elements Algorithm**
   - Counts frequency of elements using the custom hash map.
   - Uses a frequency-based bucket sort to identify the K most frequent elements efficiently.
   - Supports edge cases, including multiple elements with the same frequency and empty input.
  
3. **Unit Tests for each function**
   - Includes comprehensive unit tests with pytest to verify correctness..



