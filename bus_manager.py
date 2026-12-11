import csv
from pathlib import Path

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_integer,
    validate_phone,
    validate_status
)


BASE_DIR = Path(__file__).resolve().parent
EXPORT_DIR = BASE_DIR / "exports"


class SchoolBusManager:

    def __init__(self):
        self.data = load_data()

    def save(self):
        save_data(self.data)

    @staticmethod
    def generate_id(records, prefix):
        numbers = []

        for record in records:
            record_id = record.get("id", "")

            if record_id.startswith(prefix):
                try:
                    numbers.append(
                        int(record_id[len(prefix):])
                    )
                except ValueError:
                    continue

        return f"{prefix}{max(numbers, default=0) + 1:03d}"

    def find_record(self, collection, record_id):
        return next(
            (
                item for item in self.data[collection]
                if item["id"] == record_id
            ),
            None
        )

    def find_bus(self, bus_id):
        return self.find_record("buses", bus_id)

    def find_driver(self, driver_id):
        return self.find_record("drivers", driver_id)

    def find_route(self, route_id):
        return self.find_record("routes", route_id)

    def find_student(self, student_id):
        return self.find_record("students", student_id)

    # ---------------- BUS MANAGEMENT ----------------

    def add_bus(self, bus_number, capacity):
        bus_number = validate_text(
            bus_number, "Bus number"
        ).upper()

        capacity = validate_integer(
            capacity, "Bus capacity"
        )

        if any(
            bus["bus_number"] == bus_number
            for bus in self.data["buses"]
        ):
            raise ValueError("Bus number already exists.")

        bus = {
            "id": self.generate_id(
                self.data["buses"], "BUS"
            ),
            "bus_number": bus_number,
            "capacity": capacity,
            "driver_id": None,
            "route_id": None,
            "status": "Active"
        }

        self.data["buses"].append(bus)
        self.save()

        return bus

    def list_buses(self):
        return self.data["buses"]

    def update_bus_status(self, bus_id, status):
        bus = self.find_bus(bus_id)

        if not bus:
            raise ValueError("Bus not found.")

        status = validate_status(status)

        if status == "Inactive" and any(
            student["bus_id"] == bus_id
            for student in self.data["students"]
        ):
            raise ValueError(
                "Remove student assignments before deactivating this bus."
            )

        bus["status"] = status
        self.save()

        return bus

    # ---------------- DRIVER MANAGEMENT ----------------

    def add_driver(self, name, phone, license_number):
        name = validate_text(name, "Driver name")
        phone = validate_phone(phone)

        license_number = validate_text(
            license_number, "License number"
        ).upper()

        if any(
            driver["license_number"] == license_number
            for driver in self.data["drivers"]
        ):
            raise ValueError("License number already exists.")

        driver = {
            "id": self.generate_id(
                self.data["drivers"], "DRV"
            ),
            "name": name,
            "phone": phone,
            "license_number": license_number,
            "status": "Active"
        }

        self.data["drivers"].append(driver)
        self.save()

        return driver

    def list_drivers(self):
        return self.data["drivers"]

    def assign_driver(self, bus_id, driver_id):
        bus = self.find_bus(bus_id)
        driver = self.find_driver(driver_id)

        if not bus:
            raise ValueError("Bus not found.")

        if not driver:
            raise ValueError("Driver not found.")

        if bus["status"] != "Active":
            raise ValueError("Cannot assign a driver to an inactive bus.")

        if driver["status"] != "Active":
            raise ValueError("Driver is inactive.")

        for other_bus in self.data["buses"]:
            if (
                other_bus["driver_id"] == driver_id
                and other_bus["id"] != bus_id
            ):
                raise ValueError(
                    "Driver is already assigned to another bus."
                )

        bus["driver_id"] = driver_id
        self.save()

        return bus

    # ---------------- ROUTE MANAGEMENT ----------------

    def add_route(self, route_name, starting_point, destination):
        route_name = validate_text(
            route_name, "Route name"
        )

        starting_point = validate_text(
            starting_point, "Starting point"
        )

        destination = validate_text(
            destination, "Destination"
        )

        route = {
            "id": self.generate_id(
                self.data["routes"], "RTE"
            ),
            "route_name": route_name,
            "starting_point": starting_point,
            "destination": destination
        }

        self.data["routes"].append(route)
        self.save()

        return route

    def list_routes(self):
        return self.data["routes"]

    def assign_route(self, bus_id, route_id):
        bus = self.find_bus(bus_id)
        route = self.find_route(route_id)

        if not bus:
            raise ValueError("Bus not found.")

        if not route:
            raise ValueError("Route not found.")

        if bus["status"] != "Active":
            raise ValueError("Bus is inactive.")

        bus["route_id"] = route_id
        self.save()

        return bus

    # ---------------- STUDENT MANAGEMENT ----------------

    def add_student(
        self,
        name,
        roll_number,
        class_name,
        phone,
        bus_id
    ):
        name = validate_text(name, "Student name")

        roll_number = validate_text(
            roll_number, "Roll number"
        ).upper()

        class_name = validate_text(
            class_name, "Class"
        )

        phone = validate_phone(phone)

        bus = self.find_bus(bus_id)

        if not bus:
            raise ValueError("Bus not found.")

        if bus["status"] != "Active":
            raise ValueError("Cannot assign an inactive bus.")

        if not bus["route_id"]:
            raise ValueError(
                "Assign a route to the bus before registering students."
            )

        if any(
            student["roll_number"] == roll_number
            for student in self.data["students"]
        ):
            raise ValueError("Roll number already exists.")

        occupied = sum(
            1 for student in self.data["students"]
            if student["bus_id"] == bus_id
        )

        if occupied >= bus["capacity"]:
            raise ValueError("Bus has no available seats.")

        student = {
            "id": self.generate_id(
                self.data["students"], "STD"
            ),
            "name": name,
            "roll_number": roll_number,
            "class": class_name,
            "phone": phone,
            "bus_id": bus_id
        }

        self.data["students"].append(student)
        self.save()

        return student

    def list_students(self):
        return self.data["students"]

    def search_students(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            student
            for student in self.data["students"]
            if keyword in student["name"].lower()
            or keyword in student["roll_number"].lower()
            or keyword in student["id"].lower()
        ]

    def update_student_bus(self, student_id, new_bus_id):
        student = self.find_student(student_id)
        bus = self.find_bus(new_bus_id)

        if not student:
            raise ValueError("Student not found.")

        if not bus:
            raise ValueError("New bus not found.")

        if bus["status"] != "Active":
            raise ValueError("New bus is inactive.")

        if not bus["route_id"]:
            raise ValueError("New bus has no assigned route.")

        if student["bus_id"] == new_bus_id:
            raise ValueError("Student is already assigned to this bus.")

        occupied = sum(
            1 for item in self.data["students"]
            if item["bus_id"] == new_bus_id
        )

        if occupied >= bus["capacity"]:
            raise ValueError("New bus has no available seats.")

        student["bus_id"] = new_bus_id
        self.save()

        return student

    def remove_student(self, student_id):
        student = self.find_student(student_id)

        if not student:
            raise ValueError("Student not found.")

        self.data["students"] = [
            item for item in self.data["students"]
            if item["id"] != student_id
        ]

        self.save()

        return student

    # ---------------- REPORTS ----------------

    def bus_report(self, bus_id):
        bus = self.find_bus(bus_id)

        if not bus:
            raise ValueError("Bus not found.")

        students = [
            student
            for student in self.data["students"]
            if student["bus_id"] == bus_id
        ]

        driver = (
            self.find_driver(bus["driver_id"])
            if bus["driver_id"] else None
        )

        route = (
            self.find_route(bus["route_id"])
            if bus["route_id"] else None
        )

        return {
            "bus": bus,
            "driver": driver,
            "route": route,
            "students": students,
            "occupied": len(students),
            "available": bus["capacity"] - len(students)
        }

    def export_students(self):
        EXPORT_DIR.mkdir(exist_ok=True)

        file_path = EXPORT_DIR / "student_transport_records.csv"

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Student ID",
                "Student Name",
                "Roll Number",
                "Class",
                "Phone",
                "Bus Number",
                "Route"
            ])

            for student in self.data["students"]:
                bus = self.find_bus(student["bus_id"])

                route = (
                    self.find_route(bus["route_id"])
                    if bus and bus["route_id"] else None
                )

                writer.writerow([
                    student["id"],
                    student["name"],
                    student["roll_number"],
                    student["class"],
                    student["phone"],
                    bus["bus_number"] if bus else "Unknown",
                    route["route_name"] if route else "Unknown"
                ])

        return file_path
