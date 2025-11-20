fees_structure = {
    'python': 40000,
    'data science': 60000,
    'java': 30000,
    'aws': 20000,
    'angular': 10000,
    'frontend': 30000
}

student_data = {
    101: {
        'name': 'vaibhav',
        'email': 'vaibhav@gmail.com',
        'course': 'python',
        'tfee': 40000,
        'pfee': 20000,
        'rfee': 20000
    }
}

print("Welcome to The Kiran Academy".center(100, '-'))

while True:
    print('''
    1. Add student
    2. Show all records
    3. Update data
    4. Delete student
    5. Filter by course
    6. Search by name/email
    7. Logout
    ''')

    try:
        ch = int(input("Enter your choice (1-7): "))
    except ValueError:
        print(" Please enter a valid number.")
        continue

    if ch == 1:
        name = input("Name: ")
        email = input("Email: ")

        # Email validation
        if email.lower().endswith("@gmail.com"):
            print(" This is a Gmail address")
        else:
            print(" This is not a Gmail address")

        course = input("Course: ").lower()
        while course not in fees_structure:
            course = input("Invalid! Please enter a valid Course: ").lower()

        cfee = fees_structure[course]

        try:
            dis = float(input("Discount (%): "))
            pfee = float(input("Paid Fee: "))
        except ValueError:
            print(" Please enter numeric values only.")
            continue

        tfee = cfee - (cfee * dis / 100)
        rfee = tfee - pfee
        reg = 101 + len(student_data)

        student_data[reg] = {
            'name': name,
            'email': email,
            'course': course,
            'tfee': tfee,
            'pfee': pfee,
            'rfee': rfee
        }

        print(f" Student Added! Reg No: {reg}")

    elif ch == 2:
        if not student_data:
            print(" No records found.")
            continue

        print('-' * 136)
        print('|{:^10}|{:^20}|{:^25}|{:^15}|{:^10}|{:^10}|{:^10}|'.format(
            'RegNo', 'Name', 'Email', 'Course', 'Tfee', 'Pfee', 'Rfee'))
        print('-' * 136)

        for reg, s in student_data.items():
            print('|{:^10}|{:^20}|{:^25}|{:^15}|{:^10}|{:^10}|{:^10}|'.format(
                reg, s['name'], s['email'], s['course'], int(s['tfee']), int(s['pfee']), int(s['rfee'])))
            print('-' * 136)

    elif ch == 3:
        try:
            reg = int(input("Enter Reg. No. to update: "))
        except ValueError:
            print(" Invalid Reg. No.")
            continue

        if reg in student_data:
            print('''
            1. Update Name
            2. Update Email
            ''')
            sub_ch = int(input("Enter your choice: "))
            if sub_ch == 1:
                uname = input('New Name: ')
                student_data[reg]['name'] = uname
                print(" Name updated successfully")
            elif sub_ch == 2:
                uemail = input("New Email: ")
                student_data[reg]['email'] = uemail
                print(" Email updated successfully")
            else:
                print(" Invalid update option")
        else:
            print(" Reg. No. not found")

    elif ch == 4:
        try:
            reg = int(input("Enter Reg. No. to delete: "))
        except ValueError:
            print(" Invalid Reg. No.")
            continue

        if reg in student_data:
            del student_data[reg]
            print(" Record deleted successfully")
        else:
            print(" Reg. No. not found")

    elif ch == 5:
        c = input("Enter course name to filter: ").lower()
        found = False

        print('-' * 136)
        print('|{:^10}|{:^20}|{:^25}|{:^15}|{:^10}|{:^10}|{:^10}|'.format(
            'RegNo', 'Name', 'Email', 'Course', 'Tfee', 'Pfee', 'Rfee'))
        print('-' * 136)

        for reg, s in student_data.items():
            if s['course'] == c:
                print('|{:^10}|{:^20}|{:^25}|{:^15}|{:^10}|{:^10}|{:^10}|'.format(
                    reg, s['name'], s['email'], s['course'], int(s['tfee']), int(s['pfee']), int(s['rfee'])))
                print('-' * 136)
                found = True

        if not found:
            print(" No records found for this course.")

    elif ch == 6:
        keyword = input("Enter name or email to search: ").lower()
        found = False

        print('-' * 136)
        print('|{:^10}|{:^20}|{:^25}|{:^15}|{:^10}|{:^10}|{:^10}|'.format(
            'RegNo', 'Name', 'Email', 'Course', 'Tfee', 'Pfee', 'Rfee'))
        print('-' * 136)

        for reg, s in student_data.items():
            if keyword in s['name'].lower() or keyword in s['email'].lower():
                print('|{:^10}|{:^20}|{:^25}|{:^15}|{:^10}|{:^10}|{:^10}|'.format(
                    reg, s['name'], s['email'], s['course'], int(s['tfee']), int(s['pfee']), int(s['rfee'])))
                print('-' * 136)
                found = True

        if not found:
            print(" No student found with that keyword.")

    elif ch == 7:
        print(" Logging out... Bye!")
        break

    else:
        print(" Invalid input. Choose between 1 to 7.")
