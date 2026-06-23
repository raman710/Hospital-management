class PatientError(Exception):
   pass

Patient_records = {} 

Patient_ids = []

class Patients:
   def __init__(self , name , age , Pid):
       if age <= 0:
            raise PatientError("Age must be positive")
       

       self.name = name 
       self.age = age 
       self.Pid = Pid

class Doctor:
   def __init__(self , name , Did , specialization):
      self.name = name
      self.Did = Did
      self.specialization = specialization

def add_patients():
   try:
      name = input("Enter patient name:")
      age =  int(input("Enter patient age:"))
      Pid = int(input("Enter patient id:"))

      p = Patients( name , age , Pid)

      Patient_ids.append(Pid)

      Patient_records[Pid]={
         
         "Name" : name,
          "Age" : age         
      }
      
      with open ("hospital.txt","a")as file:
         file.write(f"{name},{age},{Pid}")

      print("patient detail added successfully!")   

   except ValueError :
      print("invalid input,please enter correct details")

   except PatientError as e:
        print("Error:", e)
   
    
def schedule_appointment():
   Pid = int(input("Enter patient id:"))

   if Pid in Patient_records:
      Doctor = input("Enter doctor name:")
      date = input("Enter date:")

      print("appointment sceduled...")
      print("Patient:",Patient_records[Pid]["Name"]) 
      print("Doctor name:",Doctor)
      print("Date:" ,date)

   else:
      print("Patient id not found")   



add_patients()      
print("Patients IDs:",Patient_ids)
print("Patients records:",Patient_records)

schedule_appointment()











































































      


