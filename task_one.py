from collections import Counter
import pprint


# Show count of alphabets in an array within O(n)
alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'a', 'e', 'a']
alp_count = {}

for char in alphabets:
	if char not in alp_count:
		alp_count[char] = alp_count.get(char, 0) + 1
	elif char in alp_count:
		alp_count[char] = alp_count.get(char, 0) + 1
# print(alp_count)

# 2nd Method to solve this
# for alp in alphabets:
# 	alp_count.setdefault(alp , alphabets.count(alp))
# print(alp_count)

# 3rd Method:
# print(Counter(alphabets))

# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------
# Find the highest paid employee in each department
employees = [
  { "name": "Ali", "department": "IT", "salary": 80000 },
  { "name": "Sara", "department": "HR", "salary": 70000 },
  { "name": "John", "department": "IT", "salary": 95000 },
  { "name": "Mike", "department": "HR", "salary": 85000 },
  { "name": "Bisc", "department": "DEV", "salary": 115000 },
  { "name": "Drag", "department": "HR", "salary": 99000 },
  { "name": "Brad", "department": "DEV", "salary": 50000 },
  { "name": "Michael", "department": "IT", "salary": 81000 }
]

highest_paid = {}

for emp in employees:
	department = emp['department']
	
	if(department not in highest_paid):
		highest_paid[department] = emp

	elif(emp['salary'] > highest_paid[department]['salary']):
		highest_paid[department] = emp

# pprint.pprint(highest_paid)

# Expected Result:
# {
#   IT: { name: "John", department: "IT", salary: 95000 },
#   HR: { name: "Mike", department: "HR", salary: 85000 }
# }

# emp_set = set()
# for i in range(len(employees)):
# 	emp_set.add(employees[i]['department'])
# emp_list = [*emp_set]
# # print(emp_set)
# # print(emp_list)
# it_list = []
# hr_list = []
# dev_list = []
# for i in range(len(emp_list)):
# 	for emp in employees:
# 		if emp['department'] == emp_list[i]:
# 			if emp_list[i] == 'IT':
# 				it_list.append(emp)
# 			if emp_list[i] == 'HR':
# 				hr_list.append(emp)
# 			if emp_list[i] == 'DEV':
# 				dev_list.append(emp)
# print("\n",it_list)
# print("\n",hr_list)
# print("\n",dev_list)

# 2nd Method to solve this
# it_dep = [emp for emp in employees if emp["department"] == "IT"]
# hr_dep = [emp for emp in employees if emp["department"] == "HR"]

# it_high_salary = 0
# hr_high_salary = 0
# dep_highest_salary = {}

# for i in range(len(it_dep)):
# 	if it_dep[i]['salary'] > it_high_salary:
# 		it_high_salary = it_dep[i]['salary']
# it_highest_emp = [dep_highest_salary.setdefault('IT',emp) for emp in employees if emp["salary"] == it_high_salary]

# for i in range(len(hr_dep)):
# 	if hr_dep[i]['salary'] > hr_high_salary:
# 		hr_high_salary = hr_dep[i]['salary']
# hr_highest_emp = [dep_highest_salary.setdefault('HR',emp) for emp in employees if emp["salary"] == hr_high_salary]

# print(dep_highest_salary)

# 3rd Method to solve this
# it_department_salary = []
# hr_department_salary = []
# employee_high_salaries = {}

# for employee in employees:
# 	if employee["department"] == "IT":
# 		it_department_salary.append(employee["salary"])
# 	elif employee["department"] == "HR":
# 		hr_department_salary.append(employee["salary"])

# for employee in employees:
# 	if employee["salary"] == max(it_department_salary):
# 		employee_high_salaries.setdefault('IT', employee)

# 	elif employee["salary"] == max(hr_department_salary):
# 		employee_high_salaries.setdefault('HR', employee)

# print(employee_high_salaries)

# it_department_salary = []
# hr_department_salary = []
# employee_high_salaries = {}

# for employee in employees:
# 	if employee["department"] == "IT":
# 		it_department_salary.append(employee["salary"])
# 	elif employee["department"] == "HR":
# 		hr_department_salary.append(employee["salary"])

# for employee in employees:
# 	if employee["salary"] == max(it_department_salary):
# 		employee_high_salaries.setdefault('IT', employee)

# 	elif employee["salary"] == max(hr_department_salary):
# 		employee_high_salaries.setdefault('HR', employee)

# print(employee_high_salaries)

# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------

# Find the first non-repeating character in a string
# random_str = "abcdceeffa"
# str_char_list = [*random_str]
# unique_char_list = []

# for char in str_char_list:
# 	if (str_char_list.count(char)) == 1:
# 		unique_char_list.append(char)
# 		break

# 2nd method to solve this 
random_str = "abccdceeffa"
char_dict={}
unique_char = ''
for char in random_str:
	if char not in char_dict:
		char_dict[char] = char_dict.get(char, 0) + 1
	elif char in char_dict:
		char_dict[char] = char_dict.get(char, 0) + 1

for uniq in char_dict:
	if char_dict[uniq] == 1:
		unique_char = uniq
		break
# print(char_dict)
# print(unique_char)
# print("First Unique Character is:", unique_char_list)
# Expected Result = "d"

# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------

# Find nth largest number in an array.
# num_list = [1,22,3,44,5,66,7,88,9]

# print("The List is: ", num_list)
# num_list.sort()
# num_list.reverse()
# print("The largest number at your nth position is: ", num_list[0])

# 2nd Method to solve this
# largest = 0

# for i in range(len(list)):
# 	if list[i] > largest:
# 		largest = list[i]

# print('the largest number of the list is: ',largest)
# print("the maximum/largest number in the array is: " , max(list))


# n = 2
# largest = [None] * n
# for num in num_list:
# 	for i in range(len(num_list)):
# 		if largest is None or num < largest:
# 			temp = num
# 			num = largest[i]
# 			largest = temp
# print(largest)
# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------

# Find 2nd largest number in an array.
numbers_array = [111,22,3,44,5,67,66,7,88]

largest = None
second_largest = None

for num in numbers_array:
	if largest is None or num > largest:
		second_largest = largest
		largest = num
	elif second_largest != largest and (second_largest is None or num > second_largest):
		second_largest = num

# print('the largest num is: ',largest)
# print('the largest num is: ',second_largest)

# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------
# Find the sum, product, average and reverse_list of number_array
sum = 0
product = 1
for num in numbers_array:
	sum += num
	product *= num
avg_num_array = sum/len(numbers_array)
# print('the sum of number array is: ', sum)
# print('the product of number array is: ', product)
# print('the avg of number array is: ', avg_num_array)

reversed_list = numbers_array[::-1]
# print('The reversed list is: ',reversed_list)
# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------

# Find the even and odd num in array
even_odd_array = [0,111,22,3,44,5,67,66,7,88]
even_num = []
odd_num = []

for num in even_odd_array:
	if num%2 == 0:
		even_num.append(num)
	elif num%2 == 1:
		odd_num.append(num)
# print('the even num are: ', even_num)
# print('the odd num are: ', odd_num)

# 2nd Method to solve this:
e_list = [e for e in even_odd_array if e%2==0]
o_list = [o for o in even_odd_array if o%2==1]
# print('the even num are: ', e_list)
# print('the even num are: ', o_list)

# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------
# Create a Copy of a List

org_list = ["Apple", "Banana", "Cherry"]

copy_material = org_list.copy()

copy_material[0] = 'GRAPES'

# print(org_list)
# print(copy_material)


# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------
# Find the longest string in this list
str_list = ["RubyOnRails", "Exercises", "Backend", "Python", "Devops", "FrontendDeployedEngineer"]
len_str = 0
long_str = []
for char_strg in str_list:
	if len(char_strg) > len_str:
		len_str = len(char_strg)

for char_strg in str_list:
	if len(char_strg) == len_str:
		long_str = char_strg

# print('the longest str in the list is ',long_str, 'have', len_str, 'characters in it')


# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------
# Turn Every Item of a List into its Square
simple_arr = [0,111,22,3,44,5,67,66,7,88]
squared_array = [sim ** 2 for sim in simple_arr]
# print(squared_array)

# ---------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------

