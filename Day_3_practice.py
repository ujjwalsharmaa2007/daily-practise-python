# ----- Day 3 -----
# Problem: Find the largest element in a list

def find_largest(arr):
    largest = arr[0]  # assume first element is the biggest... for now
    for num in arr:
        if num > largest:  # found someone bigger? update our "best so far"
            largest = num
    return largest


# test it
numbers = [3, 41, 9, 27, 5, 88, 12]
print("Largest element is:", find_largest(numbers))
