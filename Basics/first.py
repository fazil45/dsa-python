name = "mohd fazil"

print(name.find("il"))
print(name.upper())
print(name)

# first_product = input("Enter the first product price: ")
# second_product = input("Enter the second product price: ")
# third_product = input("Enter the third product price: ")

# print("The total price of the products is: ", float(first_product) + float(second_product) + float(third_product))
# print("The average price of the products is: ", (float(first_product) + float(second_product) + float(third_product)) / 3)

# superhero = input("Enter your favorite superhero: ")
# print("Your favorite superhero is: ", superhero.find("S"))

# if superhero.find("S") == -1:
#     print("Your favorite superhero does not start with the letter S.")
# elif superhero.find("S") == 0:
#     print("Your favorite superhero starts with the letter S.")
# else:
#     print("Your favorite superhero has the letter S in it, but it does not start with S.")



# for i in range(1, 10):
#     if i % 2 == 0:
#         print(i, "is even")
#     else:
#         print(i, "is odd") 


marks = [23,34,45,56,67,98,89,90]

print(marks.index(56))
print(marks.count(34))
print(marks)


def gst(price):
    new_price = price +  price * 0.18
    print("The price after adding GST is: ", new_price)

gst(399)

