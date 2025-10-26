def calculate_average(marks_dict):
    averages = {}
    for student, marks in marks_dict.items():
        avg = sum(marks) / len(marks)
        averages[student] = round(avg, 2)
    return averages
def find_top_performer(averages):
    top_student = max(averages, key=averages.get)
    return top_student
students = {
    "John": [85, 78, 92],
    "Alice": [88, 79, 95],
    "Bob": [70, 75, 80]
}
average_marks = calculate_average(students)
top_student = find_top_performer(average_marks)
print("Average Marks:", average_marks)
print("Top Performer:", top_student)
