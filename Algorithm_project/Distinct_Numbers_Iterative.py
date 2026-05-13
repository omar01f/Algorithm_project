"""
Distinct Numbers - Iterative Baseline Approach (O(n^2))
"""

def count_distinct_iterative(arr):
    """Baseline iterative approach with O(n^2) complexity."""
    distinct_count = 0
    n = len(arr)
    for i in range(n):
        is_duplicate = False
        for j in range(i):
            if arr[i] == arr[j]:
                is_duplicate = True
                break
        if not is_duplicate:
            distinct_count += 1
    return distinct_count

# --- Program Execution ---
if __name__ == "__main__":
    print("--- Distinct Numbers Calculator (Iterative) ---")
    try:
        n = int(input("Enter the number of elements: "))
        user_list = []
        for k in range(n):
            val = int(input(f"Enter element {k}: "))
            user_list.append(val)
            
        print("\nCalculating results...")
        res_iter = count_distinct_iterative(user_list)
        print(f"Result (Baseline O(n^2)): {res_iter} distinct elements")
        
    except ValueError:
        print("Invalid input. Please enter integers only.")