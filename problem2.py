def min_operations(arr, k):
    n = len(arr)
    
    # Check feasibility
    for i in range(1, n):
        if (arr[i] - arr[0]) % k != 0:
            return -1

    # Normalize
    normalized = [(x - arr[0]) // k for x in arr]
    
    normalized.sort()
    
    # Median
    median = normalized[n // 2]
    
    # Calculate operations
    ops = 0
    for x in normalized:
        ops += abs(x - median)
    
    return ops


# Input
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

print(min_operations(arr, k))