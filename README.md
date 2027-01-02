# python-practice

My LeetCode solutions in Python, grouped by concept and ordered from basic to advanced.

## Repository structure

```
python-practice/
├── 01-arrays/                      # Arrays
├── 02-strings/                     # Strings
├── 03-hashing/                     # Hashing
├── 04-two-pointers/                # Two pointers
├── 05-sliding-window/              # Sliding window
├── 06-prefix-sum/                  # Prefix sum
├── 07-binary-search/               # Binary search
├── 08-matrix/                      # Matrix
├── 09-stack-and-queue/             # Stack and queue
├── 10-linked-list/                 # Linked list
├── 11-recursion-and-backtracking/  # Recursion and backtracking
├── 12-binary-trees/                # Binary trees
├── 13-binary-search-trees/         # Binary search trees
├── 14-heap/                        # Heap and priority queue
├── 15-greedy/                      # Greedy
├── 16-intervals/                   # Intervals
├── 17-bit-manipulation/            # Bit manipulation
├── 18-graph-traversal/             # Graphs: BFS and DFS
├── 19-advanced-graphs/             # Graphs: topological sort, union find, shortest path
├── 20-trie/                        # Trie
├── 21-dp-1d/                       # Dynamic programming: 1D
├── 22-dp-2d/                       # Dynamic programming: 2D and strings
├── 23-dp-advanced/                 # Dynamic programming: advanced
├── 24-design/                      # Design
├── 25-segment-tree/                # Segment tree and Fenwick tree
├── 26-sql/                         # SQL
├── 27-math/                        # Math
└── scripts/                        # Create a solution file, rebuild the table below
```

Each folder has a `README.md` with the patterns to learn and my notes.

## Solutions

<!-- solutions:start -->
| # | Problem | Difficulty | Solution | Approach | Time | Space |
|---|---------|------------|----------|----------|------|-------|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | [Solution](03-hashing/0001_two_sum.py) | Brute force; hash map | O(n²); O(n) | O(1); O(n) |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | [In progress](10-linked-list/0002_add_two_numbers.py) | – | – | – |
| 1523 | [Count Odd Numbers in an Interval Range](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/) | Easy | [Solution](27-math/1523_count_odd_numbers_in_an_interval_range.py) | Math | O(1) | O(1) |
<!-- solutions:end -->

Where a file has more than one approach, they are listed in the order they appear in it.

## Naming

| What | Convention | Example |
|------|------------|---------|
| Folder | Two-digit order, kebab-case | `03-hashing` |
| File | Four-digit LeetCode number, snake_case title | `0001_two_sum.py` |
| Best solution | `Solution`, as on LeetCode | `class Solution` |
| Other approaches | `Solution` plus the approach | `class SolutionBruteForce` |
| Branch | `solve/` plus number and title | `solve/0217-contains-duplicate` |
| Commit and PR title | Verb, number, title | `Solve 0217 Contains Duplicate` |

## How to use

```bash
python3 scripts/new_problem.py 217    # create the file from a template
python3 -m pytest                     # run every solution's tests
python3 scripts/update_readme.py      # rebuild the solutions table
```
