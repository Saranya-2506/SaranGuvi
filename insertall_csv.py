import pandas as pd
import mysql.connector
from mysql.connector import Error
from faker import Faker 
import csv
csv_table_map={
    "/Users/saranya/Documents/studentclass_dataset.csv":"student",
    "/Users/saranya/Documents/program_dataset.csv":"program",
    "/Users/saranya/Documents/softskill_dataset.csv":"softskill",
    "/Users/saranya/Documents/placement_dataset.csv":"placement"
}
insert_queries={
    "student":"""INSERT IGNORE INTO student(student_id,student_name,age,gender,email,phone,enrollment_year,course_batch,city,graduation_year) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
    "program":"""INSERT IGNORE INTO program(program_id,student_id,language,problem_solved,assessment_complete,mini_project,certificate_earned,last_project_score) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
    "softskill":"""INSERT IGNORE INTO softskill(soft_skill_id,student_id,communication,teamwork,presentation,leadership,criticalthinking,interpersonal_skills) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
    "placement":"""INSERT IGNORE INTO placement(placement_id,student_id,mark_interview_score,internship_completed,placement_status,company_name,placement_package,interview_rounds_cleared,placement_date) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
}
try:
    conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Saranyasql",
    database="mydatabase"
)

    con=conn.cursor()
    for csv_file,table in csv_table_map.items():
        print(f"processing {table}")
        df=pd.read_csv(csv_file)
        values = [tuple(map(lambda x: x.item() if hasattr(x, "item") else x, row)) for row in df.to_numpy()]
       # values=[tuple(row) for row in df.to_numpy()]
        con.executemany(insert_queries[table],values)
    conn.commit()
    print(f"inserted {len(values)} rows into {table}")
except Error as e:
     print("error while connecting with mysql",e)

