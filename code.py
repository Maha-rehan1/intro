import numpy as np
datatype = [('name','S15'),('class',int), ('height',float)]
student = [('noor',16,30.5),('maaz',17,35.5),('Aaron',18,48.5)]
students = np.array(student,dtype=datatype)
print("The og array is: ")
print(students)
print("sort by height:")
print(np.sort(students,order = 'height'))