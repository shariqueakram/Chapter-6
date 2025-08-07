name_1 = input("Enter a name: ")
age_1 = input("Enter a age: ")
name_2 = input("Enter a name: ")
age_2 = input("Enter a age: ")
name_3 = input("Enter a name: ")
age_3 = input("Enter a age: ")
storage_dict = {name_1: age_1, name_2: age_2, name_3: age_3}
final_answer = input("Enter a name to get the age: ")
print(storage_dict[final_answer])