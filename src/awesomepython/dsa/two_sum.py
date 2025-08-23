def two_sum(arr: list[int], target: int) -> list[int]:
    """
    Find two indices in 'numbers' whose values add up to target.
    Returns a list with the indices, or an empty list if not exist.
    """
    num_to_index = {}

    for i, num in enumerate(arr):
        complement = target - num

        if complement in num_to_index:
            return [num_to_index[complement], i]

        num_to_index[num] = i
    return []


if __name__ == "__main__":
    arr = [int(x)
           for x in input("Enter array element (space separated): ").split()]
    target = int(input("Enter target number: "))
    res = two_sum(arr, target)
    print("Output: ", " ".join(map(str, res)))
