my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
my_list.insert(1,15)
another_list = [50, 60, 70]
my_list.extend(another_list)
my_list.pop(-1)
sorted_list = sorted(my_list)
index = my_list.index(30)
print(f"The index of 30 is: {index}")
