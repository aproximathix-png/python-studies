import sqlite3
con = sqlite3.connect("test.db")
cur = con.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    email TEXT UNIQUE)""")
con.commit()

def add_student():
    print("name,age and mail pls")
    name = input("name? :")
    check1 = name.strip()
    
    while check1 == "":
        print("put a valid name")
        name=input("name?")
        check1 = name.strip()

    Invalid_age = True
    while Invalid_age:       
        try:              
            print("age?")             
            age  = int(input("age :")) 
            Invalid_age = False
        except ValueError:
            print("gotta put a number")   

    mail=input("mail:")
    check = mail.strip()
    taken = True
    while taken:
        while check == "": 
                         print("cant be empty") 
                         mail=input("mail:")
                         check = mail.strip()  
        try : 
            cur.execute("""INSERT INTO students (name, age, email) VALUES (?, ?, ?)""",
            (check1, age, check))
            con.commit()
            taken = False
        except sqlite3.IntegrityError :
            print("already taken")
            taken = True   
            mail=input("mail:")
            check = mail.strip()



def display_students():
            cur.execute("SELECT * FROM students")
            record = cur.fetchall()
            if  not record :
                    print("there is no student yet")
            else:        
                    for row in record:
                        print("id",row[0])
                        print("name",row[1])
                        print("age",row[2])
                        print("mail",row[3])
            
def search_student():
    print("student id pls")
    try:
        id = int(input("id:"))
        cur.execute(
        """SELECT * FROM students WHERE id = ?""",
        (id,)) 
        student = cur.fetchone()
    except ValueError:
         print("must be a number")
         return
    if not student:
        print("student not found")
    else :
         print(student[0],student[1],student[2],student[3])


def update_student():
    print("what is your id")
    try:
        id = int(input("id  :"))
        print("yr new age ?")
        age = int(input("age : "))
        cur.execute(""" UPDATE students SET age = ? WHERE id = ?""", (age,id))
        con.commit()
    except ValueError:
        print("must be a number")
        return
    if not cur.rowcount :       
            print("no student with this id")
    else:
            print("done")

def delete_student():
     print("what user do we wanna delet")
     try:
        id = int(input("id :"))
        cur.execute(""" DELETE FROM students WHERE id = ?""", (id,))
        con.commit()
     except ValueError : 
        print("must be a number")
        return
     if not cur.rowcount:
          print("no student with this id")
     else : 
          print("done")   

def menu():
    restart = True
    while restart:
        print("what do you want to do ")
        print("1 add a student")
        print("2 display student")
        print("3 search a student")
        print("4 update a student")
        print("5 delet a student")
        print("6 exit")
        answer = input("answer :")
        while not answer.isdigit() or (answer.isdigit() and (int(answer) < 1 or int(answer) > 6)):
            print("put the right numgber")
            answer = input("number :")

        if answer == "1":
                add_student()

        elif answer == "2":
                display_students()
        elif answer =="3":
                search_student()
        elif answer == "4":
                update_student()
        elif answer == "5":
                delete_student()     
        elif answer == "6":
                restart = False
try:
    menu()
except KeyboardInterrupt:
    print("programme stopped")
finally:
     con.close()