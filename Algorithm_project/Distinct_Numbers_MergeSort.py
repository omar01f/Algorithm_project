"""
Distinct Numbers - Merge Sort Optimized Approach (O(n log n))
"""

def merge(left, right):
    """Manually merges two sorted lists into one."""
    result = []
    i = j = 0
    
    # Compare and pick the smaller element
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    """Standard recursive Merge Sort algorithm (Divide and Conquer)."""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def count_distinct_optimized(arr):
    """Counts unique elements using Merge Sort to achieve O(n log n)."""
    if not arr:
        return 0
    
    # Step 1: Sort the array (O(n log n))
    sorted_arr = merge_sort(arr)
    
    # Step 2: Linear Scan to count unique values (O(n))
    distinct_count = 1
    for i in range(1, len(sorted_arr)):
        if sorted_arr[i] != sorted_arr[i-1]:
            distinct_count += 1
            
    return distinct_count

# --- Program Execution ---
if __name__ == "__main__":
    print("--- Distinct Numbers Calculator (Merge Sort) ---")
    try:
        n = int(input("Enter the number of elements: "))
        user_list = []
        for k in range(n):
            val = int(input(f"Enter element {k}: "))
            user_list.append(val)
            
        print("\nCalculating results...")
        res_opt = count_distinct_optimized(user_list)
        print(f"Result (Optimized O(n log n)): {res_opt} distinct elements")
        
    except ValueError:
        print("Invalid input. Please enter integers only.")