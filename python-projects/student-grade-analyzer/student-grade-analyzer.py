# Student Grade Analyzer : This is the mini python project.

'''students = {"Namitha" : [65, 54, 88],
            "Hashini" : [78, 67, 80],
            "Dinethri" : [34, 23, 45], 
            "Eshan" : [28, 36, 28],
            "Vimarsha" : [77, 73, 93],
            "Bhagya" : [55, 23, 98]}'''

# 1. Calculating the average of each student and store it in a dictionary

def student_average(students):
    averages = {}
    for name, marks in students.items():
        average = sum(marks)/len(marks)
        averages[name] = average
    return averages  

# 2. Determine if the student is passed or not 

def assigned_results(averages, pass_mark):
    grades = {}
    for name , average in averages.items():
        if average >= pass_mark:
            grades[name] = 'Pass'
        else:
            grades[name] = "Fail"
    return grades

# 3. Finding the best performing student.

def selecting_top_student(averages):
    top_student, top_marks = max(averages.items(), key= lambda item : item[1])
    return top_student, top_marks


'''average_marks = {}
grades = []
# 1. Calculating the students average.
print("                                             ")
print("------- Average marks of all studnets -------")
print("                                             ")
for key, value in students.items():
    average_mark = round(sum(value)/len(value),2)
    print(f"{key} : {average_mark}")
    average_marks[key] = average_mark

print("----------------------------------------------")
print("                                              ")
print("--------Average marks of each student---------")
print("                                              ")
print(average_marks)
print("----------------------------------------------")


# 2. Determine whether each student passed or failed
print("                                              ")
print("------------Pass or Fail Students-------------")
print("                                              ")

for key, value in average_marks.items():
    if value >= 50:
        print(f"{key} : {value} - Pass")
        grades.append("Pass")
    else:
        print(f"{key} : {value} - Fail")
        grades.append("Fail")
print("----------------------------------------------")

# 3. Finding the highest performing student
print("                                              ")
print("---------------Top Student--------------------")
print("                                              ") 
top_student, top_average = max(average_marks.items(), key=lambda item: item[1])
print(f"Top Student : {top_student} : {top_average}")
print("----------------------------------------------")

# 4. Finding the class average 
print("                                              ")
print("---------------Class Average--------------------")
print("                                              ") 

class_average = round(sum(average_marks.values())/len(average_marks.values()),2)
print(f"Class_average : {class_average}")
print("----------------------------------------------")

# 5. Counting How many students have passed and How many failed
counts = {}
for grade in grades:
    if grade in counts:
        counts[grade] += 1
    else:
        counts[grade] = 1 

print(counts)'''

def main():
    students = {"Namitha" : [65, 54, 88],
            "Hashini" : [78, 67, 80],
            "Dinethri" : [34, 23, 45], 
            "Eshan" : [28, 36, 28],
            "Vimarsha" : [77, 73, 93],
            "Bhagya" : [55, 23, 98]
            }
    averages = student_average(students) #Store the each students average.
    for name,average in averages.items():
        print(f"{name} : {average:.2f}")

    results = assigned_results(averages,50) #Store results of each student
    print(results)

    best_perfomance = selecting_top_student(averages)
    best_student, best_marks = best_perfomance
    print(f"Best student : {best_student} with {best_marks} of average.")

        


if __name__ == "__main__":
    main()