class RecordDetails:
    def __init__(self, details):
        self.details = details


class MedicalRecord:
    def __init__(self, details):
        # Composition: MedicalRecord owns RecordDetails
        self.record_details = RecordDetails(details)


class Patient:
    def __init__(self, name):
        self.name = name
        self.medical_record = None


class Doctor:
    def __init__(self, name):
        self.name = name

    # Association: Doctor interacts with Patient to treat them
    def treat(self, patient, details):
        patient.medical_record = MedicalRecord(details)
        print(f"{self.name} is treating {patient.name}")


class Department:
    def __init__(self, name):
        self.name = name
        self.doctors = []

    # Aggregation: Department holds references to existing Doctor objects
    def add_doctor(self, doctor):
        self.doctors.append(doctor)


department = Department("Emergency")

doctor1 = Doctor("Dr. Ahmed")
doctor2 = Doctor("Dr. Mona")

department.add_doctor(doctor1)
department.add_doctor(doctor2)

patient = Patient("Ali")
doctor1.treat(patient, "Fever and headache")
print("Medical Record Details:", patient.medical_record.record_details.details)