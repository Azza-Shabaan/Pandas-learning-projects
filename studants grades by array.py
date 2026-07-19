#Student Grades Project
import numpy as np
grades= np.array([55, 70, 82, 91, 43, 77, 88, 60])

#Average grades
print("Average_Grades: ", grades.mean())

#Success grades
print("Succrss_Grades : ", grades[grades > 80])

#Failure grades
print("Failure_Grades : ", grades[grades < 60])

#Highest grade
print("Hightest_Grade: ", grades.max())
#lowest grade
print("Lowest_ Grade: ", grades.min())