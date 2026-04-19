

# name = "Abdulai Tamba Lebbie",
# st1 = 'Thirty, Days, i am me ..,'
# # st3 = 'Of'
# # st4 = 'Python'
# # string = st1  + st3 + st4
# # string = " ".join(string)
# print(st1.replace(",", ""))
# print(st1.swapcase())
# # print

# # print(name.find("A"))

# # def reverse_the_name(name: str) -> str:
# #     if not isinstance(name, str):
# #         raise TypeError("Inout must be a string. Please provide a valid name.")
# #     if not name:
# #         raise ValueError("Name cannot be empty. Please provide a valid name.")
# #     reversed_name = name[::-1]
# #     return reversed_name

# # if __name__ == "__main__":
# #     reversed_name = reverse_the_name(name)
# #     print(reversed_name)

numbers = [1, 2, 3, 4, 5]
straight_numbers = []

for num in numbers:
    straight_numbers.append(str(num))
print(''.join(straight_numbers))
print(type(straight_numbers))