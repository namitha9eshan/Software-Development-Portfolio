# Student Grade Analyzer : This is the mini python project.

students = {"Namitha" : [65, 54, 88],
            "Hashini" : [78, 67, 80],
            "Dinethri" : [34, 23, 45], 
            "Eshan" : [28, 36, 28],
            "Vimarsha" : [77, 73, 93],
            "Bhagya" : [55, 23, 98]}

average_marks = {}

# 1. Calculating the students average.
print("------- Average marks of all studnets -------")
for key, value in students.items():
    average_mark = round(sum(value)/len(value),2)
    print(f"{key} : {average_mark}")
    average_marks[key] = average_mark

print("----------------------------------------------")
print("Average marks of each student")
print(average_marks)
print("----------------------------------------------")


# 2. Determine whether each student passed or failed
print("----------------------------------------------")
print("Pass or Fail Students")
print("----------------------------------------------")

for key, value in average_marks.items():
    if value >= 50:
        print(f"{key} passed the exam")
    else:
        print(f"{key} failed the exam")

# 3. Finding the highest performing student 


