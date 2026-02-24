# Remove Duplicates from Sorted Array II

## 📝 Problem Description

Given an integer array `nums` sorted in non-decreasing order, remove some duplicates **in-place** such that each unique element appears **at most twice**.

The relative order of the elements must remain the same.

Since the length of the array cannot be changed in some languages, the final result must be stored in the **first `k` positions** of the array. It does not matter what remains beyond the first `k` elements.

Return `k` after placing the valid elements in the first `k` slots of `nums`.
https://thita.ai/problems/remove-duplicates-from-sorted-array-ii

⚠️ You must:
- Modify the array in-place
- Use only `O(1)` extra memory
- Not allocate another array

If all assertions pass, the solution is accepted.

---

## 📌 Examples

### Example 1
```
Input:  nums = [1,1,1,2,2,3]
Output: 5
nums = [1,1,2,2,3,_]
```

Explanation:  
The function returns `k = 5`, and the first five elements are `1, 1, 2, 2, 3`.

---

### Example 2
```
Input:  nums = [0,0,1,1,1,1,2,3,3]
Output: 7
nums = [0,0,1,1,2,3,3,_,_]
```

Explanation:  
The function returns `k = 7`, and the first seven elements are `0, 0, 1, 1, 2, 3, 3`.

---

## 💡 My Approach

This solution:

1. Uses a `while` loop to iterate through the array.
2. Maintains a counter `k` to track how many times the current number has appeared consecutively.
3. Compares each element with the previous one:
   - If different → reset the counter.
   - If same and count ≤ 2 → allow it.
   - If same and count > 2 → remove the element using `pop()`.
4. Continues adjusting the array dynamically until all elements appear at most twice.
5. Returns the final length of the modified array.

This ensures:
- At most two occurrences per unique number
- In-place modification
- Constant extra space usage

---

## ⏱ Time and Space Complexity

- **Time Complexity:** `O(n²)` in the worst case  
  (Because `pop()` shifts elements each time it is called.)

- **Space Complexity:** `O(1)`  
  (The array is modified in-place with no additional data structures.)

---

## ✅ Key Takeaways

- Maintains sorted order
- Ensures each number appears at most twice
- Modifies the array in-place
- Demonstrates careful index management while removing elements
- Highlights the cost of using `pop()` inside iteration

---

This solution focuses on correctness and in-place modification while managing duplicates dynamically during traversal.
