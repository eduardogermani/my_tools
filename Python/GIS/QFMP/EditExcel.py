'''
Script to add Q1 and Q3 as head and tail lines to the Pickup and Delivery trips.
Reads the sheet "PickUp&Deliveries_Q1" and writes in 'PickUp&Deliveries_Q1a' (that must exist)
User must change path and filename at line 9
'''
import xlwings as xw
import pandas as pd

filePath = r"C:\Users\egerm\Downloads\220907_Main_Expanded_v2.xlsx"

pd.set_option('display.max_columns', None)

# Open Excel file and worksheets
wb = xw.Book(filePath)
sheet_PD = wb.sheets['PickUp&Deliveries_Q1']
sheet_Main = wb.sheets['Main']
sheet_PD_out = wb.sheets['PickUp&Deliveries_Q1a']

# Create pandas dataframes
df_PD = sheet_PD.range('A3:R11308').options(pd.DataFrame, header=1, index=False).value
df_main = sheet_Main.range('A6:T5455').options(pd.DataFrame, header=1, index=False).value

#Identify subset of interest (one record per ID)
last = df_PD.groupby("ID").ID3.transform(max) == df_PD.ID3

# Create line Q1
new_records_Q1 = df_PD[last].copy()
new_records_Q1 = new_records_Q1.merge(df_main, on=["ID"], suffixes=("","_main"))
new_records_Q1["ID3"] = new_records_Q1["ID3"].transform(lambda x: x[:-2]+"-0")
new_records_Q1["ID2"] = new_records_Q1["ID2"].transform(lambda x: x[:-2]+"-0")
new_records_Q1["Sheet"] = "Main"
new_records_Q1["Latitude"] = new_records_Q1["Q1_1"]
new_records_Q1["Longitude"] = new_records_Q1["Q1_2"]
new_records_Q1["Purpose"] = "Start"
new_records_Q1["Description"] = ""
new_records_Q1["Duration"] = 0
new_records_Q1["Sequence"] = 0

# Create line Q3
new_records_Q3 = df_PD[last].copy()
new_records_Q3 = new_records_Q3.merge(df_main, on=["ID"], suffixes=("","_main"))
new_records_Q3["ID3"] = new_records_Q3["ID3"].transform(lambda x: x[:-2]+"-99")
new_records_Q3["ID2"] = new_records_Q3["ID2"].transform(lambda x: x[:-2]+"-99")
new_records_Q3["Sheet"] = "Main"
new_records_Q3["Latitude"] = new_records_Q3["Q3_1"]
new_records_Q3["Longitude"] = new_records_Q3["Q3_2"]
new_records_Q3["Purpose"] = "End"
new_records_Q3["Description"] = ""
new_records_Q3["Duration"] = 0
new_records_Q3["Sequence"] = 99

# Append to main dataframe
df_final = pd.concat([df_PD, new_records_Q1, new_records_Q3])

# Sort to put new rows in place
df_final = df_final.sort_values(by=["SurveyPoint","RecordID","Sequence"], ignore_index=True)

# Write back to Excel
sheet_PD_out["A3"].options(index=False).value = df_final
