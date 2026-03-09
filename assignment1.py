#### Calculating Pizza Slices Distribution

# total_number_of_pizzas = 15
slices_per_pizza = 3
# number_of_attendees = 5

def calculate_slices(total_pizzas, slices_per_pizza, attendees):

    total_slices = total_pizzas * slices_per_pizza
    slices_per_person = total_slices // attendees

    left_over_slices = total_slices % attendees
    
    return total_slices, slices_per_person, left_over_slices


total_pizzas = int(input("Enter total number of pizzas: "))

number_of_attendees = int(input("Enter number of attendees: "))
attendees = number_of_attendees

attendees, slices_per_person, left_over_slices = calculate_slices(
    total_pizzas, slices_per_pizza, attendees)

# attendees_int = int(attendees)
print("* " * 10)
print(f"With the {attendees} number of attendes, Each person gets {slices_per_person} slices")
print("* " * 10)
print(f"The remaing slices are {left_over_slices} slices")
print("* " * 10)
