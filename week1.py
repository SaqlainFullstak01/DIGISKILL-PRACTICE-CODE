i = 4
rows = i
cols = i
matrix = []
for i in range(rows):
    row = []
    for c in range(cols):
        row.append(0)
    matrix.append(row)
for row in matrix:
    print(' '.join(map(str, row)))


for level in range(1, rows + 1):
    print(' ' * (rows - level) + '*' * (2 * level - 1))

s = 'PYTHON'
rev = ""
for ch in s:
    rev = ch + rev
print(rev)
for ch in s:
    rev = ch + s
print(rev)


student = {"NAME" : "ALI", "AGE" : 17, "GRADE": "A"}
for key in student:
    print(key)
for key in student:
    print(student[key])
for key in student:
    print(key, ":", student[key])
student_list = [
    {"NAME" : "ALI", "AGE" : 17, "GRADE": "A"},
    {"NAME" : "SARA", "AGE" : 14, "GRADE": "A+"}
]

for students in student_list:
    print(f"Name: {students.get('NAME', '')} | Age: {students.get('AGE', '')} | Grade: {students.get('GRADE', '')}")

# lecture data 2
# OOP / OBJECT ORIENTED PROGRAMS
# CLASS / OBJECT
# CLASS = BLUE PRINT LIKE IF WE WANT TO BUILD A HOUS SO FIRST WE NEED THEIR MAP OR BLUE PRINT IN THAT BASE WE 
# BUILD A HOUSE THAT REAL WORLD EXAMPLE OF OOP THOSE WE USE IN PROGRAMING 

class car:  # BLUE PRINT
    def __init__(self, color):
        self.color = color
    def start(self):
        print(f"{self.color} is started")
# FRIST OBJECT
my_car = car("Red")
my_car.start()

# SECOND OBJECT
Ali_car = car("Black")
Ali_car.start()


# lecture data 3
# CLASS / OBJECT
# MORE EXAMPLES OF OOP / CLASSES/ OBJECTS 
class jeep: # BLUE PRINT
    def move(self):
        print("Jeep is Moving")
# FIRST OBJECT
my_jeep = jeep()
my_jeep.move()

class startjeep: # BLUE PRINT
    color = 'WHITE'
    def jeepstarting(self):
        print(f"{self.color} jeep is moving")
# FIRST OBJECT
myjeepstart = startjeep()
myjeepstart.jeepstarting()

class modifycar: # BLUE PRINT
    color = 'GRAY' # LOCAL VARIABLE
    def modecar(self): # SELF ARGUMENT TAKE CLASS OBJECT AS A PARAMETER / ARGUMENT
        print(f"{self.color} car is moving/modified")
    def setcolor(self, newcolor):
        self.color = newcolor
# FRIST OBJECT
my_modifycar = modifycar() # THIS IS JUST OBJECT NOT A CALLING CLASS OR FUNCTION METHOD IN CLASS ITS JUST INITIATED THE CLASS
my_modifycar.setcolor("YELLOW") # AM GIVING VARIABLE TO THIS CLASS AND IT WILL REPLACE CLASS LOCAL VARIABLE INTO GLOBAL VARIABLE OR IGNORE LOCAL VARIABLE
my_modifycar.modecar() # NOW AM CALL MODCAR FUNCTION FROM CLASS / BLUE PRINT 

