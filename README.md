# Assignment 6: Medians and Order Statistics & Elementary Data Structures

## Overview

This project implements selection algorithms and fundamental data structures in Python. The goal is to understand how different algorithms perform when finding order statistics and how basic data structures operate in practice.

---

## Project Structure


assignment6/

selection_algorithms.py # Randomized and deterministic selection algorithms
data_structures.py # Stack, Queue, Linked List implementations
performance_test.py # Runtime comparison of selection algorithms
README.md # Project documentation


---

## Features

### Part 1: Selection Algorithms
- Randomized Quickselect (expected O(n))
- Deterministic Median of Medians (worst-case O(n))
- Handles arrays with duplicate values
- Performance testing on multiple input sizes

### Part 2: Data Structures
- Stack (LIFO)
- Queue (FIFO)
- Singly Linked List
- Basic operations: insert, delete, traverse

---

## Requirements

- Python 3.x
- No external libraries required

---

## How to Run

### 1. Clone the repository


git clone <your-repo-link>
cd assignment6


---

### 2. Run selection algorithm demo


python selection_algorithms.py


---

### 3. Run data structures demo


python data_structures.py


---

### 4. Run performance tests


python performance_test.py


This will output execution times for both selection algorithms across different input sizes.

---

## Example Output

Array size: 1000
Randomized Select Time: 0.0021 seconds
Deterministic Select Time: 0.0058 seconds

---

## Key Concepts Covered

- Order statistics (kth smallest element)
- Divide and conquer algorithms
- Time and space complexity analysis
- Fundamental data structures

---

## Observations

- Randomized Quickselect performs faster in most practical cases.
- Median of Medians guarantees stable performance in worst-case scenarios.
- Data structure choice significantly affects efficiency depending on use case.

---

## Author

Aman Shah

---

## Notes

This project is created for academic purposes and demonstrates core algorithmic concepts in a simple and understandable way.
