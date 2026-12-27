# Student Planner
# Student1: Adwa Alhabib
# Student2: Raghad Almeaither


def nonempty_input(message):
    # this function is additional (it keeps asking user until input is not empty)
    user_text=input(message).strip()
    while user_text == "":
        print("Error! please enter a message ")
        user_text = input(message).strip()
    return user_text


def get_due_date():
    # this function is additional (1-checks the date format if it follows the required )
    #(2- asks again if its doesn't follow the required)

    while True:
        date_text = input("Due date (DD/MM/YYYY): ").strip()
        date_sections = date_text.split("/")
        if len(date_sections) != 3:
            print("Error please use DD/MM/YYYY")
        elif len(date_sections[0]) != 2 or len(date_sections[1]) != 2 or len(date_sections[2]) != 4:
            print("Error please use DD/MM/YYYY")
        elif not (date_sections[0].isdigit() and date_sections[1].isdigit() and date_sections[2].isdigit()):
            print("Error please use DD/MM/YYYY")
        else:
            return date_text


def get_task_id():
    #this function is additional (it checks if the ID is a positive integer)
    user_id= input("Enter task ID: ").strip()
    is_valid = user_id != ""
    for digit in user_id:
        if digit  not in "0123456789":
            is_valid = False
            break
    if not is_valid:
        print("Error! Task ID must be a positive integer")
        return None
    task_id = int(user_id)
    if task_id == 0:
        print("Error! Task ID must be greater than zero")
        return None
    return task_id


priority_choices = {"1": "High", "2": "Medium", "3": "Low"}


def get_priority():
    # this function is additional(checks the priority choice and returns the users choice)
    user_choice= input(" Choose Priority (1=High, 2=Medium, 3=Low): ").strip()
    while user_choice not in priority_choices:
        print("Error! Choose 1, 2, or 3")
        user_choice = input("Priority (1=High, 2=Medium, 3=Low): ").strip()
    return priority_choices[user_choice]




def display_menu():
    print()
    print("STUDENT PLANNER")
    print("-" * 40)
    print("1. Add a task")
    print("2. Edit a task")
    print("3. Delete a task")
    print("4. Find a task by ID")
    print("5. List all tasks")
    print("6. List tasks by course")
    print("7. List tasks by priority")
    print("8. Mark a task as completed")
    print("9. View task summary")
    print("10. Exit")
    print("-" * 40)


def add_task(tasks, next_task_id):
    title = nonempty_input("Task title: ")
    course = nonempty_input("Course name: ")
    due_date =get_due_date()
    priority = get_priority()
    task = {
        "id": next_task_id,
        "title": title,
        "course": course,
        "due_date": due_date,
        "priority": priority,
        "status": "Pending"
    }
    tasks.append(task)
    print("Task added successfully. Task ID:", next_task_id)
    return next_task_id + 1


def find_task_by_id(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def display_task(task):
    print("ID:", task["id"])
    print("Title:", task["title"])
    print("Course:", task["course"])
    print("Due date:", task["due_date"])
    print("Priority:", task["priority"])
    print("Status:", task["status"])
    print("-" * 40)


def edit_task(tasks):
    # this function edits one choice from the user
    task_id = get_task_id()
    if task_id is None:
        return
    task = find_task_by_id(tasks, task_id)

    if task is None:
        print("Task not found")
        return
    print("1. Title")
    print("2. Course")
    print("3. Due date")
    print("4. Priority")
    print("5. Cancel")
    choice = input("Enter your choice: ").strip()
    #changes the selected choice
    if choice == "1":
        task["title"] = nonempty_input("Task title: ")
    elif choice == "2":
        task["course"] = nonempty_input("Course name: ")
    elif choice == "3":
        task["due_date"] = get_due_date()
    elif choice == "4":
        task["priority"] = get_priority()
    elif choice == "5":
        print("Edit cancelled.")
        return
    else:
        print("Error! Invalid field  choice")
        return
    print("Task Updated Successfully")


def delete_task(tasks):
    # this function deletes task by its id
    task_id = get_task_id()
    if task_id is None:
        return
    task = find_task_by_id(tasks, task_id)
    if task is None:
        print("Task not found")
    else:
        tasks.remove(task)
        print("Task" ,(task_id),"deleted successfully")


def list_all_tasks(tasks):
    # this function displays all tasks
    if len(tasks) == 0:
        print("No tasks available")
        return
    else:
        print("-"*3,"All Tasks","-"*3)
    for task in tasks:
        display_task(task)


def list_tasks_by_course(tasks):
    # this function shows all tasks of one course
    course =nonempty_input("Enter course name or code :")
    course=course.lower()
    count=0
    for task in tasks:
        tasks_for_course=task["course"]
        tasks_for_course=tasks_for_course.lower()
        if tasks_for_course==course:
            if count==0:
                print("-"*3,"Tasks for",course,"-"*3)
            display_task(task)
            count=count+1
    if count==0:
        print("No tasks found for this course")


def list_tasks_by_priority(tasks):
    priority = get_priority()
    count=0
    for task in tasks:
        if task["priority"] == priority:
            if count==0:
                  print("-" * 3, priority, "Priority Tasks", "-" * 3)
            display_task(task)
            count=count+1

    if count==0:
        print("No", priority, "priority tasks found")


def mark_task_completed(tasks):
    task_id = get_task_id()
    if task_id is None:
        return
    task = find_task_by_id(tasks, task_id)
    if task is None:
        print("Task is not found")
    elif task["status"] == "Completed":
        print("task" ,task_id ,"is already Completed")
    else:
        task["status"] = "Completed"
        print("Task",task_id ,"mark as Completed")


def show_summary(tasks):
    total = len(tasks)
    completed = 0
    for task in tasks:
        if task["status"] == "Completed":
            completed += 1
    pending = total - completed

    if total == 0:
        percentage = 100.0
    else:
        percentage = (completed / total) * 100

    print("---Task Summary---")
    print("Total tasks: " ,total)
    print("pending tasks :" ,pending)
    print("completed tasks :" ,completed)
    print(f"completion percentage:{percentage:.1f}%")


def main():
    tasks = []
    next_task_id = 1
    while True:
        display_menu()
        choice = input("Enter your choice : ").strip()

        if choice == "1":
            next_task_id=add_task(tasks, next_task_id)
        elif choice == "2":
            edit_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            task_id = get_task_id()
            if task_id is not None:
                task = find_task_by_id(tasks,task_id)
                if task is None:
                     print("Task not found")
                else:
                     print("-" * 3, "Task Details", "-" * 3)
                     display_task(task)
        elif choice == "5":
            list_all_tasks(tasks)
        elif choice == "6":
            list_tasks_by_course(tasks)
        elif choice == "7":
            list_tasks_by_priority(tasks)
        elif choice == "8":
            mark_task_completed(tasks)
        elif choice == "9":
            show_summary(tasks)
        elif choice == "10":
            print("Goodbye!")
            break
        else:
            print("Invalid choice please try again")


main()
