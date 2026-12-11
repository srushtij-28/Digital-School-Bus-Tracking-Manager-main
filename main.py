from bus_manager import SchoolBusManager


manager = SchoolBusManager()


def separator():
    print("=" * 65)


def show_menu():
    separator()
    print("        SCHOOL BUS TRACKING MANAGER")
    separator()

    print("1. Add Bus")
    print("2. View Buses")
    print("3. Add Driver")
    print("4. View Drivers")
    print("5. Assign Driver to Bus")
    print("6. Add Route")
    print("7. View Routes")
    print("8. Assign Route to Bus")
    print("9. Register Student")
    print("10. View Students")
    print("11. Search Students")
    print("12. Change Student Bus")
    print("13. Remove Student")
    print("14. Update Bus Status")
    print("15. Generate Bus Report")
    print("16. Export Student Records")
    print("0. Exit")

    separator()


def add_bus():
    print("\nADD BUS")

    number = input("Bus Number: ")
    capacity = input("Seat Capacity: ")

    bus = manager.add_bus(number, capacity)

    print("Bus added successfully!")
    print("Bus ID:", bus["id"])


def view_buses():
    buses = manager.list_buses()

    if not buses:
        print("No buses registered.")
        return

    for bus in buses:
        report = manager.bus_report(bus["id"])

        print(f"""
Bus ID       : {bus['id']}
Bus Number   : {bus['bus_number']}
Capacity     : {bus['capacity']}
Occupied     : {report['occupied']}
Available    : {report['available']}
Driver ID    : {bus['driver_id'] or 'Not Assigned'}
Route ID     : {bus['route_id'] or 'Not Assigned'}
Status       : {bus['status']}
""")
        separator()


def add_driver():
    print("\nADD DRIVER")

    name = input("Driver Name: ")
    phone = input("Phone Number: ")
    license_number = input("License Number: ")

    driver = manager.add_driver(
        name, phone, license_number
    )

    print("Driver added successfully!")
    print("Driver ID:", driver["id"])


def view_drivers():
    drivers = manager.list_drivers()

    if not drivers:
        print("No drivers registered.")
        return

    for driver in drivers:
        print(
            f"{driver['id']} | {driver['name']} | "
            f"{driver['phone']} | "
            f"{driver['license_number']} | "
            f"{driver['status']}"
        )


def assign_driver():
    bus_id = input("Bus ID: ")
    driver_id = input("Driver ID: ")

    manager.assign_driver(bus_id, driver_id)

    print("Driver assigned successfully!")


def add_route():
    print("\nADD ROUTE")

    name = input("Route Name: ")
    start = input("Starting Point: ")
    destination = input("Destination: ")

    route = manager.add_route(
        name, start, destination
    )

    print("Route added successfully!")
    print("Route ID:", route["id"])


def view_routes():
    routes = manager.list_routes()

    if not routes:
        print("No routes registered.")
        return

    for route in routes:
        print(
            f"{route['id']} | {route['route_name']} | "
            f"{route['starting_point']} -> "
            f"{route['destination']}"
        )


def assign_route():
    bus_id = input("Bus ID: ")
    route_id = input("Route ID: ")

    manager.assign_route(bus_id, route_id)

    print("Route assigned successfully!")


def register_student():
    print("\nREGISTER STUDENT")

    if not manager.list_buses():
        print("Please add a bus first.")
        return

    view_buses()

    name = input("Student Name: ")
    roll = input("Roll Number: ")
    class_name = input("Class: ")
    phone = input("Phone Number: ")
    bus_id = input("Bus ID: ")

    student = manager.add_student(
        name, roll, class_name, phone, bus_id
    )

    print("Student registered successfully!")
    print("Student ID:", student["id"])


def view_students():
    students = manager.list_students()

    if not students:
        print("No students registered.")
        return

    for student in students:
        bus = manager.find_bus(student["bus_id"])

        print(f"""
Student ID : {student['id']}
Name       : {student['name']}
Roll No.   : {student['roll_number']}
Class      : {student['class']}
Phone      : {student['phone']}
Bus        : {bus['bus_number'] if bus else 'Unknown'}
""")
        separator()


def search_students():
    keyword = input("Enter student name, roll number or ID: ")

    results = manager.search_students(keyword)

    if not results:
        print("No matching students found.")
        return

    for student in results:
        print(
            f"{student['id']} | {student['name']} | "
            f"{student['roll_number']} | {student['class']}"
        )


def change_student_bus():
    student_id = input("Student ID: ")

    view_buses()

    new_bus_id = input("New Bus ID: ")

    manager.update_student_bus(
        student_id, new_bus_id
    )

    print("Student bus assignment updated!")


def remove_student():
    student_id = input("Student ID: ")

    student = manager.remove_student(student_id)

    print(
        f"Student {student['name']} removed successfully."
    )


def update_bus_status():
    bus_id = input("Bus ID: ")

    print("Available statuses: Active, Inactive")
    status = input("New Status: ")

    manager.update_bus_status(bus_id, status)

    print("Bus status updated successfully!")


def generate_bus_report():
    bus_id = input("Enter Bus ID: ")

    report = manager.bus_report(bus_id)
    bus = report["bus"]

    print("\nBUS REPORT")
    separator()

    print("Bus Number:", bus["bus_number"])
    print("Capacity:", bus["capacity"])
    print(
        "Driver:",
        report["driver"]["name"] if report["driver"] else "Not Assigned"
    )

    if report["route"]:
        print("Route:", report["route"]["route_name"])
        print("Starting Point:", report["route"]["starting_point"])
        print("Destination:", report["route"]["destination"])
    else:
        print("Route: Not Assigned")

    print("Total Students:", report["occupied"])
    print("Available Seats:", report["available"])

    print("\nSTUDENT LIST")

    for student in report["students"]:
        print(
            f"{student['id']} | "
            f"{student['name']} | "
            f"{student['class']}"
        )

    separator()


def export_records():
    path = manager.export_students()

    print("Student records exported successfully!")
    print("File:", path)


def main():
    actions = {
        "1": add_bus,
        "2": view_buses,
        "3": add_driver,
        "4": view_drivers,
        "5": assign_driver,
        "6": add_route,
        "7": view_routes,
        "8": assign_route,
        "9": register_student,
        "10": view_students,
        "11": search_students,
        "12": change_student_bus,
        "13": remove_student,
        "14": update_bus_status,
        "15": generate_bus_report,
        "16": export_records
    }

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Thank you for using School Bus Manager!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except (ValueError, RuntimeError) as error:
                print("\nError:", error)
            except OSError as error:
                print("\nFile operation error:", error)
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
