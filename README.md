## Digital School Bus Tracking Manager

Project Description

The Digital School Bus Tracking Manager is a Python-based application designed to manage school transportation records.

It allows administrators to register buses, maintain driver information, create routes, register students, and assign students to available buses.

The application also monitors bus seat capacity and generates transportation reports.

Features

* Bus registration and management.
* Driver registration.
* Driver-to-bus assignment.
* Bus route management.
* Student transportation registration.
* Student-to-bus assignment.
* Seat availability tracking.
* Student search functionality.
* Student bus transfer.
* Student removal.
* Bus-wise passenger reports.
* CSV export functionality.

Technologies Used

* Python
* JSON
* CSV
* Object-Oriented Programming
* File Handling
* Input Validation

Project Structure

School_Bus_Tracking_Manager/
│
├── main.py
├── bus_manager.py
├── storage.py
├── validators.py
├── data/
│   └── .gitkeep
├── exports/
│   └── .gitkeep
├── requirements.txt
├── .gitignore
└── README.md

Installation

Step 1: Clone the repository

git clone https://github.com/YOUR_USERNAME/School_Bus_Tracking_Manager.git

Step 2: Open the project folder

cd Day412_School_Bus_Tracking_Manager

Step 3: Create a virtual environment (optional)

python -m venv venv

Step 4: Activate the virtual environment

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

Step 5: Run the application

python main.py

No external packages are required.

Application Workflow

1. Register a school bus.
2. Add driver details.
3. Create a transportation route.
4. Assign a driver and route to the bus.
5. Register students.
6. Assign students to available buses.
7. Monitor seat availability.
8. Generate bus-wise reports.
9. Export student transport records.

Example

Bus Number: MH-05-AB-1234

Capacity: 40 Students

Route: Kalyan to School

Driver: Amit Patil

Registered Students: 32

Available Seats: 8

The application automatically calculates occupied and available seats from student assignments.

Data Storage

All application data is stored locally in:

data/bus_data.json

Exported CSV files are stored in:

exports/

Personal student records are excluded from Git using .gitignore.

Important Notes

* This is a local record-management application, not a live GPS tracking system.
* Each student can have one bus assignment at a time.
* A bus cannot exceed its registered seat capacity.
* A driver can be assigned to only one bus at a time.
* Students can only be assigned to active buses with routes.

Future Improvements

* Add a Tkinter graphical interface.
* Integrate GPS-based live bus tracking.
* Add parent login functionality.
* Add student attendance tracking.
* Add pickup and drop-off notifications.
* Add MySQL database support.
* Generate PDF transportation reports.
* Add route distance and travel-time information.

Learning Outcomes

This project helps practice:

* Python classes and objects.
* JSON data management.
* CSV export.
* CRUD operations.
* Searching and filtering.
* Input validation.
* Data relationships.
* Seat capacity calculations.
* Modular programming.
