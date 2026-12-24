import sqlite3 as sql
import pandas as pd #import libraries

conn=sql.connect("data/clarity.db") #connect to database

patients_df=pd.read_csv("data/patients.csv") #read csv files into dataframes
visits_df=pd.read_csv("data/visits.csv")
labs_df=pd.read_csv("data/labs.csv")

#patients_df "Take this table I have in memory..." .
# to_sql( "...and save it into SQL..." 
# "patients": Names the new table in your database
# #conn: Uses your active database connection.
# index=False: Leaves out the extra row-number column.
# if_exists="replace": Deletes the old table and writes a fresh one each time you run it.
patients_df.to_sql("patients", conn, index=False, if_exists="replace") #Write each DataFrame into a SQL table
visits_df.to_sql("visits", conn, index=False, if_exists="replace")
labs_df.to_sql("labs", conn, index=False, if_exists="replace")

print(pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn))


joined_df = pd.read_sql("SELECT patients.patient_id,patients.age,patients.sex,visits.wait_time_minutes, labs.systolic_bp, labs.diastolic_bp, patients.distance_km,visits.no_show FROM visits JOIN labs ON visits.patient_id = labs.patient_id JOIN patients ON visits.patient_id = patients.patient_id ", conn)
print (joined_df)

print(joined_df.columns.tolist())

joined_df.to_sql("analytics", conn, index=False, if_exists="replace")
print(pd.read_sql("SELECT COUNT (*) FROM analytics",conn))
print("Correlation:", joined_df["systolic_bp"].corr(joined_df["wait_time_minutes"])) #correlation

joined_df["high_bp"] = joined_df["systolic_bp"] >= 140
print(joined_df.groupby("high_bp")["wait_time_minutes"].mean())