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

def top_performing_student(averages):
    top_student, top_average = max(averages.items(), key= lambda item : item[1])
    return top_student, top_average
# 4. Finding the weakest student 
def worst_performing_student(averages):
    worst_student, worst_average = min(averages.items(), key = lambda item : item[1])
    return worst_student, worst_average

# 5. Finding the class average.

def calculate_class_average(averages):
    return sum(averages.values())/len(averages)

# 6. Calculating how many pass and fail

def count_results(results):
    result_counts = {"Pass" : 0, "Fail" :0}
    for result in results.values():
        if result == "Pass":
            result_counts["Pass"] += 1
        elif result == "Fail":
            result_counts["Fail"] += 1
    return result_counts 


    



'''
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

    best_student, best_average = top_performing_student(averages) #Store the details of a best performing stundet as a tuple 
    print(f"Best student : {best_student} with {best_average:.2f} of average.")

    worst_student, worst_average = worst_performing_student(averages)
    print(f"Worst Student : {worst_student} with {worst_average:.2f} ")

    class_average = calculate_class_average(averages)
    print(f"The Class Average : {class_average:.2f}")

    counts = count_results(results)
    print(counts)
    
        


if __name__ == "__main__":
    main()