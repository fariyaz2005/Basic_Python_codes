def linear_search(arr, x):
    for i in range(len(arr)):
        if arr[i] == x:
            return i  # Return the index if element is found
    return -1  # Return -1 if element is not found

# Example usage:
arr = [4, 2, 7, 1, 9, 5]
x = 7
result = linear_search(arr, x)
if result != -1:
    print(f"Element {x} is present at index {result}.")
else:
    print(f"Element {x} is not present in the array.")
