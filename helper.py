# Helper functions and classes for Task Management Application

# Constants
APPNAME = "Task Masters"

# Menu instructions
choose_instruction = 'Choose one of the above options(Enter the number before instructions):'

#Opening menu
def open_menu ():
    print (f'Welcome to {APPNAME}')
    print ('1.Sign Up')
    print ('2. Log In ')
    
    print(choose_instruction)


# Main menu
def main_menu ():
    print (f'Hello {User.username}, what would you like to do today?')
    print ('1. View Profile')
    print ('2. Create Task')
    print ('3. Edit Task')
    print ('4. Delete Task')
    print ('5. View Task')
    print ('6. Exit')

    print (choose_instruction)


# View Task menu
def viewTask_menu():
    print (f'Hello {User.username}, which tasks would you like to view?')
    print ('1. Completed Tasks')
    print ('2. Incomplete Tasks')

    print (choose_instruction)


# Exit menu
def exit_menu():
    print (f'Goodbye {User.username}! Thanks for using {APPNAME}.')

# Task class definition
class Task:
    def __init__(self, task_name, description, date_started, completion_date, status):
        self.task_name = task_name
        self.description =  description       
        self.date_started = date_started
        self.completion_date = completion_date  
        self.status = status

    # String representation of the Task object
    def __str__(self):
        return f'Task Name: {self.task_name}\nDescription: {self.description}\nDate Started: {self.date_started}\nCompletion Date: {self.completion_date}\nStatus: {self.status}'
    
# User class definition
class User:
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email
        self.tasks = [] #list to hold user's tasks

    def __str__(self):
        return f'Username: {self.username}\nEmail: {self.email}\nNumber of Tasks: {len(self.tasks)}'
    
    # Creating task and assigning it to the user
    def create_task(self, task):
        self.tasks.append(task)
    
    # Deleting a task by task name
    def delete_task(self, task_name):
        self.tasks = [task for task in self.tasks if task.task_name != task_name]
    
    # Fetching a task by task name
    def get_task(self, task_name):
        for task in self.tasks:
            if task.task_name == task_name:
                return task
        return None
    
    # Fetching all tasks
    def get_tasks(self):
        return self.tasks
    
    # Editing a task by task name
    def edit_task(self, task_name, new_task):
        for i, task in enumerate(self.tasks):
            if task.task_name == task_name:
                self.tasks[i] = new_task
                return True
        return False
    
    # Viewing tasks by status
    def view_tasks_by_status(self, status):
        return [task for task in self.tasks if task.status == status]
    
    # Viewing complete tasks
    def view_all_tasks(self):
        for task in self.tasks:
            if  task.status == 'Completed':
                return task
            
    # Viewing incomplete tasks
    def view_incomplete_tasks(self):
        for task in self.tasks:
            if  task.status == 'Incomplete':
                return task


def authenticate(user, password):
    return user.password == password

def register_user(username, password, email):
    return User(username, password, email)

def login_user(user, password):
    if authenticate(user, password):
        return True
    return False

def get_user_info(user):
    return str(user)

def get_task_info(task):
    return str(task)
    
def list_tasks(user):
    return [str(task) for task in user.tasks]

def list_tasks_by_status(user, status):
    return [str(task) for task in user.view_tasks_by_status(status)]

def list_all_tasks(user):
    return [str(task) for task in user.view_all_tasks()]

def update_task(user, task_name, new_task):
    return user.edit_task(task_name, new_task)

def remove_task(user, task_name):
    user.delete_task(task_name)

def add_task(user, task):
    user.create_task(task)  

def exit_application(user):
    exit_menu()

# Save User information and their tasks to data.txt
# def save_user_data(user, filename='data.txt'):
#     with open(filename, 'a') as file:
#         file.write(f'User: {user.username}, Email: {user.email}, Password: {user.password}\n')
#         for task in user.tasks:
#             file.write(f'  Task: {task.task_name}, Description: {task.description}, Status: {task.status}\n')



def get_username(user):
    return user.username
def get_email(user):
    return user.email
def get_password(user):
    return user.password
def set_username(user, new_username):
    user.username = new_username
def set_email(user, new_email):
    user.email = new_email
def set_password(user, new_password):
    user.password = new_password
def get_task_name(task):
    return task.task_name
def get_task_description(task):
    return task.description