from faker import Faker 
import csv
import random
from datetime import date
fake=Faker('en_IN')

def generate_enrollment_year():
    return random.choice(['2020','2021','2022','2023','2024','2025'])
def generate_course_batch():
    return random.choice(['AIML','DATA SCIENCE','AI','CLOUDCOMPUTING','TESTING'])
def generate_graduation_year():
    return random.choice(['2025','2026','2027','2028','2029'])
def generate_gender():
    return random.choice(['male','female','other'])
def calculate_age(dob):
    today=date.today()
    return today.year-dob.year-((today.month,today.day)<(dob.month,dob.day))
def generate_language():
         return random.choice(['python','c','c++','Java','SQL','.NET'])
def generate_status():
    return random.choice(['Ready','NotReady','Placed'])
def generate_package():
    return random.choice(['300000','400000','500000','600000','700000'])
start_date=date(2020,1,1)
end_date=date(2025,12,31)

with open('studentclass_dataset.csv','w',newline='')as file:
    writer=csv.writer(file)
    writer.writerow(['student_id','student_name','age','gender','email','phone','enrollment_year','course_batch','city','graduation_year'])
    for i in range(500):
        dob=fake.date_of_birth(minimum_age=18,maximum_age=30)
        age=calculate_age(dob)
        writer.writerow([
         fake.unique.random_int(min=1,max=500),
         fake.name(),
         age,
         generate_gender(),
         fake.email(),
         fake.phone_number()[:20],
         generate_enrollment_year(),
         generate_course_batch(),
         fake.city(),
         generate_graduation_year()])
        
with open('program_dataset.csv','w',newline='')as file1:
    writer=csv.writer(file1)
    writer.writerow(['program_id','student_id','language','problem_solved','assessment_complete','mini_project','certificate_earned','last_project_score'])
    for i in range(500):
        writer.writerow([
         fake.random.randint(1,500),
         fake.random.randint(1,500),
         generate_language(),
         fake.random.randint(1,100),
         fake.random.randint(1,100), 
         fake.random.randint(1,100), 
         fake.random.randint(1,100), 
         fake.random.randint(1,100)])
with open('softskill_dataset.csv','w',newline='')as file2:
    writer=csv.writer(file2)
    writer.writerow(['soft_skill_id','student_id','communication','teamwork','presentation','leadership','criticalthinking','interpersonal_skills'])
    for i in range(500):
        writer.writerow([
         fake.random.randint(1,500),
         fake.random.randint(1,500),
         fake.random.randint(1,100),
         fake.random.randint(1,100),

         
         fake.random.randint(1,100), 
         fake.random.randint(1,100), 
         fake.random.randint(1,100), 
         fake.random.randint(1,100)])
with open('placement_dataset.csv','w',newline='')as file3:
    writer=csv.writer(file3)
    writer.writerow(['placement_id','student_id','mark_interview_score','internship_completed','placement_status','company_name','placement_package','interview_rounds_cleared','placement_date'])
    for i in range(500):
        writer.writerow([
         fake.random.randint(1,500),
         fake.random.randint(1,500),
         fake.random.randint(1,100),
         fake.random.randint(1,10),
         generate_status(), 
         fake.company(), 
         generate_package(), 
         fake.random.randint(1,5),
         fake.date_between(start_date=start_date,end_date=end_date)])