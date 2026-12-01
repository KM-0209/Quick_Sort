import math

## This program will sort 6 to 12 numbers using a quick sort algorithm.
print("This program will sort 6 to 12 numbers using a quick sort algorithm.")

### Get the number of numbers to sort from the user
num_of_numbers = int(input("Enter the number of numbers you want to sort (between 6 and 12): "))
while num_of_numbers < 6 or num_of_numbers > 12:
    print("Please enter a valid number between 6 and 12.")
    num_of_numbers = int(input("Enter the number of numbers you want to sort (between 6 and 12): "))

numbers = []

### Get the numbers from the user
for i in range(num_of_numbers):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

print("Original (unsorted) list:" + str(numbers))


### Define the quick sort function
def quick_sort(my_list): 
    ### Base case: if the list has 0 or 1 elements, it is already sorted
    if len(my_list) <= 1:
        return my_list
    elif len(my_list) % 2 == 0:
        midpoint = (len(my_list) // 2) - 1
        pivot = math.ceil(my_list[midpoint])
    else:
        pivot = math.ceil(my_list[len(my_list) // 2])

    less_than_pivot = []
    greater_than_pivot = []
    equal_to_pivot = []

    ### Partition the list into three lists: less than pivot, greater than pivot, and equal to pivot
    for number in my_list:
        if number < pivot:
            less_than_pivot.append(number)
        elif number > pivot:
            greater_than_pivot.append(number)
        else:
            equal_to_pivot.append(number)
    
    ### Recursively sort the less than and greater than lists, and concatenate them with the equal to list
    my_list = quick_sort(less_than_pivot) + equal_to_pivot + quick_sort(greater_than_pivot)
    return my_list

print("Sorted list: " + str(quick_sort(numbers)))
