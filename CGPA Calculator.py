print('=' * 60)
print('Welcome to the CGPA Calculator'.center(60))
print('=' * 60)
print('-' * 80)
print(f'''This Software is to calculate the CGPA of your 9 courses,by providing it with
the grade(A-F) and unit of each courses'''.center(80))
print('-' * 80)
counter=0
total_units=0
total_marks=0
course_totalname=[]
print('-' * 70)
while counter <9:
    course_name=input(f'Enter the name of the course no.{counter + 1}: ')
    course_totalname.append(course_name)
    Course_G=input(f'Enter the grade of {course_name} (A-F): ')#to collect the grade of the course
    if Course_G == 'a':
        Course_U=int(input(f'Enter the Unit of {course_name}: '))
        mark=Course_U * 5
        print('-' * 50)
    elif Course_G == 'b':
        Course_U=int(input(f'Enter the Unit of {course_name}: '))
        mark=Course_U * 4
    elif Course_G == 'c':
        Course_U=int(input(f'Enter the Unit of {course_name}: '))
        mark=Course_U * 3
    elif Course_G == 'd':
        Course_U=int(input(f'Enter the Unit of {course_name}: '))
        mark=Course_U * 2
    elif Course_G == 'e':
        Course_U=int(input(f'Enter the Unit of {course_name}: '))
        mark=Course_U * 1
    elif Course_G == 'f':
        Course_U=int(input(f'Enter the Unit of {course_name}: '))
        mark=Course_U * 0
    else:
        print(f'You Have entered a wrong grade!')
    total_units=int(total_units) + Course_U
    total_marks=int(total_marks) + mark
    counter+=1
print('-' * 70)
CGPA=total_marks/total_units
print('-' * 50)
print(f'courses offering:')
for names in course_totalname:
    print(names)
print('-' * 50)
print(f'***     Your CGPA for these courses is: {CGPA}     ***')