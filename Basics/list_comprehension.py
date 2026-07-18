#list comprehension list

doubles = []

for x in range(1, 11):
    doubles.append(pow(x, 2))
print(doubles)

#list comprehension

doubles1 = [pow(x, 2) for x in range(1, 11)]
print(doubles1)

list_num = [2, 3, 5, 6 , 8]
all_even = [x for x in list_num if x % 2 ==0]
print(all_even)

list_num = [2, 3, 5, 6 , 8]
all_odd = [x for x in list_num if x % 2 !=0]
print(all_odd)


triples = [y ** 3 for y in range(1, 11)]
print(triples)
square = [z * z  for z in range(1, 11)]
print(square)


fruits = ["apple", "orange", "banana", "coconut"]
fruits = [fruit.upper() for fruit in fruits]
print(fruits)

fruits = [fruit.lower() for fruit in ['APPLE', 'ORANGE', 'BANANA', 'COCONUT']]
print(fruits)

fruit_char = [fruit[0] for fruit in fruits]
print(fruit_char)



list_numbers = [1, -2, 3, -4, 5, -6]

positve_nums = [num for num in list_numbers if num >= 0]
print(positve_nums)

negative_nums = [num for num in list_numbers if num < 0]
print(negative_nums)


grades = [85, 42, 79, 90, 56, 61, 30]

passing_Grades = [grade for grade in grades if grade >= 60]
print(passing_Grades)