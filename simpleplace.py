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
 
    
    st.title("PLACEMENT ELIGIBILITY APPLICATION")
    st.header("Dashboard")
    button_click=st.button ("placement management")
    cursor0=con.cursor()
    cursor0.execute("SELECT s.student_id,s.student_name,pa.placement_package FROM student s JOIN placement pa ON s.student_id=pa.student_id WHERE pa.placement_package>1000")
    value0=cursor0.fetchall()
    df=pd.DataFrame(value0,columns=['student_id','name','package'])
    st.dataframe(df)
    st.write("student performance tracking")

    bslider=st.slider("performance",min_value=50,max_value=100)
    cursor17=con.cursor()
    cursor17.execute(f"SELECT s.student_name FROM student s JOIN softskill sof ON s.student_id=sof.student_id WHERE sof.average_softskill={bslider}")
    value17=cursor17.fetchall()
    df=pd.DataFrame(value17,columns=['name'])
    st.dataframe(df)
    cursor17.close()
    
    
          
    options=["Average Student List","Top 15 Student List","Many Problems Solved students","Students With more Internships", "Students Who are all Not Ready For Placement","Students Who Are All Get Placed With High Salary","Overall Student Performance List","Top Final project score","Many certificates earned students List","Academic year 2025 batch list"]
    selected_option=st.selectbox("select your option",options)
    if selected_option==options[0]:
        cursor1=con.cursor()
        cursor1.execute("SELECT s.student_id,s.student_name FROM student s JOIN program p ON s.student_id=p.student_id  JOIN softskill sof ON p.student_id=sof.student_id WHERE p.average_score BETWEEN 50 AND 60 AND sof.average_softskill BETWEEN 50 AND 60")
        value1=cursor1.fetchall()
        df=pd.DataFrame(value1,columns=['student_id','name'])
        st.dataframe(df)
        cursor1.close()
        
    elif selected_option==options[1]:
        cursor2=con.cursor()
        cursor2.execute("SELECT s.student_id,s.student_name,p.average_score FROM student s JOIN program p ON s.student_id=p.student_id JOIN softskill sof ON p.student_id=sof.student_id ORDER BY p.average_score DESC,sof.average_softskill DESC")
        value2=cursor2.fetchall()
        df=pd.DataFrame(value2,columns=['student_id','name','average_score '])
        st.dataframe(df)
        cursor2.close()
      
    elif selected_option==options[2]:
        cursor3=con.cursor()
        cursor3.execute("SELECT s.student_id,s.student_name,p.problem_solved FROM student s JOIN program p ON s.student_id=p.student_id ORDER BY p.problem_solved DESC")
        value3=cursor3.fetchall()
        df=pd.DataFrame(value3,columns=['student_id','name','problemsolved'])
        st.dataframe(df)
        cursor3.close()
       
    elif selected_option==options[3]:
        cursor4=con.cursor()
        cursor4.execute("SELECT s.student_id,s.student_name,pa.internship_completed FROM student s JOIN placement pa ON s.student_id=pa.student_id ORDER BY pa.internship_completed DESC")
        value4=cursor4.fetchall()
        df=pd.DataFrame(value4,columns=['student_id','name','internship'])
        st.dataframe(df)
        cursor4.close()
       
    elif selected_option==options[4]:
        cursor5=con.cursor()
        cursor5.execute("SELECT s.student_id,s.student_name FROM student s JOIN placement pa ON s.student_id=pa.student_id WHERE pa.placement_status='NotReady'")
        value5=cursor5.fetchall()
        df=pd.DataFrame(value5,columns=['student_id','name'])
        st.dataframe(df)
        cursor5.close()
        
    elif selected_option==options[5]:
        cursor6=con.cursor()
        cursor6.execute("SELECT s.student_id,s.student_name,pa.placement_package FROM student s JOIN placement pa ON s.student_id=pa.student_id ORDER BY pa.placement_package DESC")
        value6=cursor6.fetchall()
        df=pd.DataFrame(value6,columns=['student_id','name','package'])
        st.dataframe(df)
        cursor6.close()
        
    elif selected_option==options[6]:
        cursor7=con.cursor()
        cursor7.execute("SELECT s.student_id,s.student_name,p.average_score FROM student s JOIN program p ON s.student_id=p.student_id  JOIN softskill sof ON p.student_id=sof.student_id WHERE p.average_score BETWEEN 50 AND 100 AND sof.average_softskill BETWEEN 50 AND 100")
        value7=cursor7.fetchall()
        df=pd.DataFrame(value7,columns=['student_id','name','average'])
        st.dataframe(df)
        cursor7.close()
     
    elif selected_option==options[7]:
        cursor8=con.cursor()
        cursor8.execute("SELECT s.student_id,s.student_name,p.last_project_score FROM student s JOIN program p ON s.student_id=p.student_id ORDER BY p.last_project_score DESC")
        value8=cursor8.fetchall()
        df=pd.DataFrame(value8,columns=['student_id','name','finalprojectscore'])
        st.dataframe(df)
        cursor8.close()
       
    elif selected_option==options[8]:
        cursor9=con.cursor()
        cursor9.execute("SELECT s.student_id,s.student_name,p.certificate_earned FROM student s JOIN program p ON s.student_id=p.student_id ORDER BY p.certificate_earned DESC")
        value9=cursor9.fetchall()
        df=pd.DataFrame(value9,columns=['student_id','name','certificate'])
        st.dataframe(df)
        cursor9.close()
    
    elif selected_option==options[9]:
        cursor10=con.cursor()
        cursor10.execute("SELECT student_id,student_name FROM student WHERE graduation_year=2025")
        value10=cursor10.fetchall()
        df=pd.DataFrame(value10,columns=['student_id','name'])
        st.dataframe(df)
        cursor10.close()
   

       # st.sidebar.selectbox('select anyone',[])

    radio_click=st.radio("select student details",[".NET","python","Java","c","c++","SQL"],index=2)
    if radio_click==".NET":
        cursor11=con.cursor()
        cursor11.execute("SELECT s.student_id,s.student_name FROM student s JOIN program p ON s.student_id=p.student_id WHERE p.language='.NET'")
        value11=cursor11.fetchall()
        df=pd.DataFrame(value11,columns=['ID','name'])
        st.dataframe(df)
        cursor11.close()
     
    elif radio_click=="python":
        cursor12=con.cursor()
        cursor12.execute("SELECT s.student_id,s.student_name FROM student s JOIN program p ON s.student_id=p.student_id WHERE p.language='python'")
        value12=cursor12.fetchall()
        df=pd.DataFrame(value12,columns=['ID','name'])
        st.dataframe(df)
        cursor12.close()
        
    elif radio_click=="Java":
        cursor13=con.cursor()
        cursor13.execute("SELECT s.student_id,s.student_name FROM student s JOIN program p ON s.student_id=p.student_id WHERE p.language='Java'")
        value13=cursor13.fetchall()
        df=pd.DataFrame(value13,columns=['ID','name'])
        st.dataframe(df)
        cursor13.close()
        
    elif radio_click=="c":
        cursor14=con.cursor()
        cursor14.execute("SELECT s.student_id,s.student_name FROM student s JOIN program p ON s.student_id=p.student_id WHERE p.language='c'")
        value14=cursor14.fetchall()
        df=pd.DataFrame(value14,columns=['ID','name'])
        st.dataframe(df)
        cursor14.close()
       
    elif radio_click=="c++":
        cursor15=con.cursor()
        cursor15.execute("SELECT s.student_id,s.student_name FROM student s JOIN program p ON s.student_id=p.student_id WHERE p.language='c++'")
        value15=cursor15.fetchall()
        df=pd.DataFrame(value15,columns=['ID','name'])
        st.dataframe(df)
        cursor15.close()
        
    elif radio_click=="SQL":
        cursor16=con.cursor()
        cursor16.execute("SELECT s.student_id,s.student_name FROM student s JOIN program p ON s.student_id=p.student_id WHERE p.language='SQL'")
        value16=cursor16.fetchall()
        df=pd.DataFrame(value16,columns=['ID','name'])
        st.dataframe(df)
        cursor16.close()
      

except Error as e:
    print("error while connecting with mysql",e)