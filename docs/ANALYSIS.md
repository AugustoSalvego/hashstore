# HashStore - Asymptotic and Empirical Analysis

## 1. Implemented Structure

HashStore implements a Hash Table with Separate Chaining. Each bucket stores a list of entries. Collisions are resolved by appending multiple entries to the same bucket.

The hash function is a simple polynomial function implemented manually for educational purposes. The table resizes when the load factor reaches the configured limit.

## 2. Variables

Let:

- `n` = number of stored records
- `m` = number of buckets
- `α = n / m` = load factor
- `k` = length of the bucket chain being inspected

## 3. Insert / Update Complexity

The `put(key, value)` operation computes the bucket index and scans only the target bucket.

### Best Case - Ω(1)

The target bucket is empty, or the searched key is found immediately at the beginning of the chain.

### Average Case - Θ(1) amortized

Assuming a good distribution of keys and a bounded load factor, the expected chain length is constant. Resizing costs Θ(n), but it happens only after many insertions, so the amortized cost remains Θ(1).

### Worst Case - O(n)

If all keys collide into the same bucket, insertion or update may need to scan the entire chain.

## 4. Search Complexity

The `get(key)` operation computes the bucket index and scans the corresponding chain.

### Best Case - Ω(1)

The key is the first element in the chain.

### Average Case - Θ(1)

With a bounded load factor and uniform hashing, the expected chain length is constant.

### Worst Case - O(n)

If all keys are in the same bucket, the search may inspect all records.

## 5. Delete Complexity

The `delete(key)` operation also scans a single bucket and removes the matching entry.

### Best Case - Ω(1)

The key is found immediately.

### Average Case - Θ(1)

With uniform hashing and bounded load factor, the expected number of comparisons is constant.

### Worst Case - O(n)

If all records collide into one bucket, deletion may require scanning the entire chain.

## 6. Listing Complexity

The `items()` method visits every bucket and every stored entry.

Therefore, its time complexity is Θ(n + m). Since resizing keeps `m = Θ(n)`, this becomes Θ(n).

## 7. Rehash Complexity

When resizing occurs, all existing records are reinserted into a new bucket array.

The resize operation costs Θ(n), but it does not happen on every insertion. Therefore, insertion remains Θ(1) amortized.

## 8. Space Complexity

The table stores:

- `m` buckets
- `n` entries

Therefore, space complexity is Θ(n + m). With a bounded load factor, `m = Θ(n)`, so the practical space complexity is Θ(n).

## 9. Empirical Validation

The benchmark script tests ordered, reversed, and random input sequences with exponentially increasing input sizes. It collects:

- insertion time
- search time
- total time
- critical comparisons
- collisions
- maximum bucket size
- rehash count

The benchmark also compares HashStore against Python's built-in `dict` as a practical baseline.

## 10. Worst-Case Validation

The `scripts/worst_case_demo.py` file intentionally forces all keys into bucket zero. This proves empirically that the worst case requires a linear number of comparisons, matching the theoretical O(n) bound.
