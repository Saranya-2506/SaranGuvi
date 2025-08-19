import streamlit as st
import pandas as pd
import mysql.connector
from mysql.connector import Error




try:
    con=mysql.connector.connect(
    host ="localhost",
    user ="root",
    password ="Saranyasql",
    database="mydatabase"
)
 
    conn=con.cursor()
    conn.execute("""SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA='mydatabase' AND TABLE_NAME='program' AND COLUMN_NAME='average_score'""")
    if not conn.fetchone():
         conn.execute("ALTER TABLE program ADD COLUMN average_score DECIMAL(5,2)")
         print("average_score column added")
    else:
         print("average_score column exists")
    updatequery="""UPDATE program SET average_score=(problem_solved+assessment_complete+mini_project+certificate_earned+last_project_score)/25 """
    conn.execute(updatequery)
    conn.execute("SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA='mydatabase' AND TABLE_NAME='softskill' AND COLUMN_NAME='average_softskill'")
    if not conn.fetchone():
        conn.execute("ALTER TABLE softskill ADD COLUMN average_softskill DECIMAL(5,2)")
        print("softskill table altered")
    else:
        print("average_softskill exists")
        updatequery1="""UPDATE softskill SET average_softskill=(communication+teamwork+presentation+leadership+criticalthinking+interpersonal_skills)/6"""
        conn.execute(updatequery1)
    updatequery2="""UPDATE placement SET placement_package=NULL WHERE placement_status IN ('NotReady','Ready')"""
    conn.execute(updatequery2)
    print("values updated for package")
    updatequery3="""UPDATE placement SET placement_date=NULL WHERE placement_package IS NULL"""
    conn.execute(updatequery3)
    print("date updated")

   
    
    conn.close()
    con.close()
  

except Error as e:
    print("error while connecting with mysql",e)