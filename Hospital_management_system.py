import json
import os

# Patient Class
class Patient:
    def __init__(self, pid, name, age, disease, bill=0, charges=None):
        self.pid = pid
        self.name = name
        self.age = age
        self.disease = disease
        self.bill = bill
        self.charges = charges if charges else []

    def display(self):
        print(f"{self.pid} | {self.name} | {self.age} | {self.disease} | Bill: {self.bill}")

    def to_dict(self):
        return {
            "pid": self.pid,
            "name": self.name,
            "age": self.age,
            "disease": self.disease,
            "bill": self.bill,
            "charges": self.charges
        }


# Doctor Class
class Doctor:
    def __init__(self, did, name, specialization, timing):
        self.did = did
        self.name = name
        self.specialization = specialization
        self.timing = timing  # Here we use string input for timing entry

    def display(self):
        print(f"{self.did} | {self.name} | {self.specialization} | {self.timing}")

    def to_dict(self):
        return {
            "did": self.did,
            "name": self.name,
            "specialization": self.specialization,
            "timing": self.timing
        }


# Hospital Class
class Hospital:
    def __init__(self):
        self.patients = []
        self.doctors = []
        self.appointments = []
        self.emergency_stack = []
        self.load_data()

    # Save data in file
    def save_data(self):
        with open("patients.json", "w") as f:
            json.dump([p.to_dict() for p in self.patients], f, indent = 4)

        with open("doctors.json", "w") as f:
            json.dump([d.to_dict() for d in self.doctors], f, indent=4)

    def load_data(self):
        if os.path.exists("patients.json"):
            with open("patients.json", "r") as f:
                for p in json.load(f):
                    self.patients.append(Patient(**p))

        if os.path.exists("doctors.json"):
            with open("doctors.json", "r") as f:
                for d in json.load(f):
                    self.doctors.append(Doctor(**d))

    # Validation
    def patient_exists(self, pid):
        return any(p.pid == pid for p in self.patients)

    def doctor_exists(self, did):
        return any(d.did == did for d in self.doctors)

    # Patient Data Class
    def add_patient(self):
        pid = input("ID: ")
        if self.patient_exists(pid):
            print("ID exists!")
            return

        name = input("Name: ")
        age = input("Age: ")
        disease = input("Disease: ")

        self.patients.append(Patient(pid, name, age, disease))
        self.save_data()
        print("Patient added")

    def view_patients(self):
        print("\n--- Patients ---")
        for p in self.patients:
            p.display()

    def search_patient(self):
        key = input("Enter ID or Name: ").lower()
        for p in self.patients:
            if key in p.pid.lower() or key in p.name.lower():
                p.display()
                return
        print("Not found")

    def update_patient(self):
        pid = input("Enter ID: ")
        for p in self.patients:
            if p.pid == pid:
                p.name = input("New Name: ") or p.name
                p.age = input("New Age: ") or p.age
                p.disease = input("New Disease: ") or p.disease
                self.save_data()
                print("Updated")
                return
        print("Not found")

    def discharge_patient(self):
        pid = input("Enter ID: ")
        for p in self.patients:
            if p.pid == pid:
                self.generate_receipt(p)
                self.patients.remove(p)
                self.save_data()
                print("Discharged")
                return
        print("Not found")

    # Doctor Data Class
    def add_doctor(self):
        did = input("ID: ")
        if self.doctor_exists(did):
            print("ID exists!")
            return

        name = input("Name: ")
        spec = input("Specialization: ")

        # Timing class for doctors
        timing = input("Enter Timing (e.g. 9 AM to 2 PM): ")

        self.doctors.append(Doctor(did, name, spec, timing))
        self.save_data()
        print("Doctor added")

    def view_doctors(self):
        print("\n--- Doctors ---")
        for d in self.doctors:
            d.display()

    # Appointment Class
    def book_appointment(self):
        pid = input("Patient ID: ")
        did = input("Doctor ID: ")

        if not self.patient_exists(pid) or not self.doctor_exists(did):
            print("Invalid IDs")
            return

        self.appointments.append((pid, did))
        print("Appointment booked")

    def view_appointments(self):
        print("\n--- Appointments ---")
        for a in self.appointments:
            print(f"Patient {a[0]} -> Doctor {a[1]}")

    def cancel_appointment(self):
        pid = input("Patient ID: ")
        self.appointments = [a for a in self.appointments if a[0] != pid]
        print("Cancelled")

    # Billing Class all bills defined
    def billing(self):
        pid = input("Patient ID: ")
        for p in self.patients:
            if p.pid == pid:
                desc = input("Charge: ")
                amount = float(input("Amount: "))
                p.charges.append((desc, amount))
                p.bill += amount
                self.save_data()
                print("Bill updated")
                return
        print("Not found")

    def generate_receipt(self, p):
        print("\n--- RECEIPT ---")
        for d, a in p.charges:
            print(f"{d}: {a}")
        print("Total:", p.bill)

    # Emergency cases class
    def add_emergency(self):
        pid = input("Emergency Patient ID: ")
        self.emergency_stack.append(pid)
        print("Added")

    def handle_emergency(self):
        if self.emergency_stack:
            print("Handling:", self.emergency_stack.pop())
        else:
            print("No emergencies")

    # Like a Menu but it gives total entries of patients and doctors also generated bill.
    def dashboard(self):
        print("\n--- DASHBOARD ---")
        print("Total Patients:", len(self.patients))
        print("Total Doctors:", len(self.doctors))
        print("Total Revenue:", sum(p.bill for p in self.patients))


# Main
h = Hospital()

while True:
    print("\n===== HOSPITAL SYSTEM =====")
    print("1 Add Patient")
    print("2 View Patients")
    print("3 Search Patient")
    print("4 Update Patient")
    print("5 Add Doctor")
    print("6 View Doctors")
    print("7 Book Appointment")
    print("8 View Appointments")
    print("9 Cancel Appointment")
    print("10 Billing")
    print("11 Emergency Add")
    print("12 Handle Emergency")
    print("13 Dashboard")
    print("14 Discharge Patient")
    print("15 Exit")

    c = input("Choice: ")

    if c == "1": h.add_patient()
    elif c == "2": h.view_patients()
    elif c == "3": h.search_patient()
    elif c == "4": h.update_patient()
    elif c == "5": h.add_doctor()
    elif c == "6": h.view_doctors()
    elif c == "7": h.book_appointment()
    elif c == "8": h.view_appointments()
    elif c == "9": h.cancel_appointment()
    elif c == "10": h.billing()
    elif c == "11": h.add_emergency()
    elif c == "12": h.handle_emergency()
    elif c == "13": h.dashboard()
    elif c == "14": h.discharge_patient()
    elif c == "15":
        print("Exiting...")
        break
    else:
        print("Invalid choice")
        