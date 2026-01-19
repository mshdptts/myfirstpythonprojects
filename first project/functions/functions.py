import json, os

DATA_FILE = "students_list.json"

def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except:
        return []

def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4, ensure_ascii=False)

def create_student(students):
    name = input("Enter name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    while True:
        age_str = input("Enter age: ").strip()
        try:
            age = int(age_str)
            if age < 0:
                print("Age must be >= 0.")
                continue
            break
        except ValueError:
            print("Enter a valid number.")
    
    
    if students:
       
        ids = [int(s.get("id", 0)) for s in students]
        next_id = max(ids) + 1
    else:
       
        next_id = 1
    
    student = {"id": next_id, "name": name, "age": age}
    students.append(student)
    save_students(students)
    print(f"Student added! ID: {next_id}")

def list_students(students):
    if not students:
        print("no students registered yet")
        return
    for student in students:
        print("-" * 40)
        print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}")
        print("-" * 40)
def find_students_by_id(students, id):
    for idx, s in enumerate(students):
        if str(s.get("id")) == str(id):
            return idx
        
    try:
        i = int(id) 
        if 0 <= i < len(students):
            return i
    except Exception:
        pass
    return None
def update_student(students):
    identity = input("enter id ").strip()
    index = find_students_by_id(students, identity)
    if index is None:
        print("student not found")
        return
    s = students[index]
    newname = input(f"enter new name (current: {s.get('name')}): ").strip()
    if newname:
        s['name'] = newname
        while True:
            newagestr = input(f"please enter new age (current: {s.get('age')}): ").strip()
            try:
                newage = int(newagestr)
                if newage > 0:
                    s['age'] = newage
                    break
                else:
                    print("age must be >= 0")
            except ValueError:
                print("please enter a valid number")   
    students[index] = s
    save_students(students)
    print("Student updated.")

def delete_student(students):
    ident = input("enter id ").strip()
    index = find_students_by_id(students, ident)
    if index is None:
        print("student not found")
        return
    removed = students.pop(index)
    save_students(students)
    print("Student deleted.")
    print(f"Removed {removed.get('name')} (ID: {removed.get('id')}).")

def search_students(students):
    name = input("enter name to search: ").strip()
    if not name:
        print("name cannot be empty")
        return
    search_name = name.lower()

    found = [student for student in students if student.get("name", "").lower() == search_name]
    
    if not found:
        print("no students found with that name")
        return
    
    print("search results:")
    for student in found:
        print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}")

def sort_students(students):
    if not students:
        print("no students to sort")
        return
    print("sort by: 1. Name 2. Age")
    choice = input(choice).strip()
    match choice:
        case "1":
            students.sort(key=lambda s: s.get("name", "").lower())
        case "2":
            students.sort(key=lambda s: s.get("age", 0))
        case _:
            print("invalid choice")
            return

    
                    

