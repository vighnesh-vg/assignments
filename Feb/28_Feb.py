"""
Assignment copied from: 28_Feb.pdf

28/02/2026
Assignment Name: Storytelling with Graphs
Description: Create a bar chart, a pie chart, histogram, and write a short data
story explaining trends.

import matplotlib.pyplot as plt
students = ["Asha", "Rahul", "Meena", "Kiran", "Arjun"]
marks = [85, 72, 91, 67, 78]
plt.bar(students, marks)
plt.title("Student Marks Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()
plt.pie(marks, labels=students, autopct='%1.1f%%')
plt.title("Marks Distribution")
plt.show()
plt.hist(marks, bins=5)
plt.title("Marks Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

Short Data Story (Trends)
The dataset shows the marks of five students. From the bar chart, Meena has the highest
marks, while Kiran has the lowest. The pie chart shows that Meena contributes the largest
portion of total marks, indicating strong performance compared to others. The histogram
shows that most marks fall between 70 and 90, suggesting that the class performance is
generally good with only a few lower scores. Overall, the data indicates that most students
scored in the mid to high range.
"""


# Extracted Python code from the assignment PDF.
import matplotlib.pyplot as plt
students = ["Asha", "Rahul", "Meena", "Kiran", "Arjun"]
marks = [85, 72, 91, 67, 78]
plt.bar(students, marks)
plt.title("Student Marks Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()
plt.pie(marks, labels=students, autopct='%1.1f%%')
plt.title("Marks Distribution")
plt.show()
plt.hist(marks, bins=5)
plt.title("Marks Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
