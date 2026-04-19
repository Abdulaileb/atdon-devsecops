# # i am learning binary search algorithm
# books = ["The Great Gatsby", "To Kill a Mockingbird", "1984", "Pride and Prejudice", "The Catcher in the Rye"]

# moudles = ["math", "science", "history", "literature", "art"]
# def search(arry, target):
#     left, right = 0, len(arry) -1

#     while left <= right:
#         mid = left + (right - left) // 2

#         if arry[mid] == target:
#             return mid
#         elif arry[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return -1
# print(search(books, "1984"))  # Output: 2
# print(search(moudles, "history"))  # Output: 2


# Binary search 
low = 0
high = -1
