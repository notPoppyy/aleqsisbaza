
import sqlite3

con=sqlite3.connect("students.db")
cur=con.cursor()

cur.execute("""
            create table if not exists students(
            id integer primary key Autoincrement,
            name text,
            age integer)
            """)
cur.execute("""
            create table if not exists grades(
            id integer primary key Autoincrement,
            student_id integer,
            subject text,
            grade integer,
            foreign key (student_id) references students(id))
            """)

con.commit()


def add_student():
    name=input("შეიყვანეთ სტუდენტის სახელი: ")
    age=int(input("შეიყვანეთ ასაკი: "))

    cur.execute(
        "insert into students(name,age) values(?,?)",
        (name,age)
    )

    con.commit()


def add_grade():
    student_id=int(input("შეიყვანეთ სტუდენტის id: "))
    subject=input("შეიყვანეთ საგანი: ")
    grade=int(input("შეიყვანეთ ქულა: "))

    cur.execute("""
        insert into grades(student_id,subject,grade)
        values(?,?,?)
    """, (student_id,subject,grade))

    con.commit() 


def show_students():
    cur.execute("select*from students")
    students=cur.fetchall()

    print(" სტუდენტები ")
    for k in students:
        print(f"id: {k[0]}  სახელი: {k[1]}  ასაკი: {k[2]}")

    print()

def update_student():
    student_id=int(input("შეიყვანეთ სტუდენტის id: "))
    new_name=input("ახალი სახელი: ")
    new_age=int(input("ახალი ასაკი: "))

    cur.execute("""
        update students
        set name=?,age=?
        where id=?
    """, (new_name,new_age,student_id))

    con.commit()


def delete_student():
    student_id = int(input("შეიყვანეთ წასაშლელი სტუდენტის id: "))
    cur.execute("delete from grades where student_id=?",(student_id,))
    cur.execute("delete from students where id=?",(student_id,))

    con.commit()

def show_grades():
    student_id=int(input("შეიყვანეთ სტუდენტის id: "))
    cur.execute("""
        select students.name,grades.subject,grades.grade
        from grades
        inner join students
        on grades.student_id=students.id
        where students.id=?
    """, (student_id,))

    grades=cur.fetchall()

    print(" შეფასებები ")
    for k in grades:
        print(f"სტუდენტი: {k[0]}  საგანი: {k[1]}  ქულა: {k[2]}")

    print()


def show_history():
    cur.execute("""
        SELECT students.name, grades.subject, grades.grade
        FROM grades
        INNER JOIN students
        ON grades.student_id = students.id
        ORDER BY grades.id DESC
    """)

    history=cur.fetchall()
    print(" შეფასებების ისტორია ")
    for k in history:
        print(f"სტუდენტი: {k[0]}  საგანი: {k[1]}  ქულა: {k[2]}")

    print()


while True:
    x=input("აირჩიეთ ოპერაცია: ")

    if x=="1":
        add_student()
    elif x=="2":
        show_students()
    elif x=="3":
        update_student()
    elif x=="4":
        delete_student()
    elif x=="5":
        add_grade()
    elif x=="6":
        show_grades()
    elif x=="7":
        show_history()
    elif x=="0":
        break
    

con.close()
