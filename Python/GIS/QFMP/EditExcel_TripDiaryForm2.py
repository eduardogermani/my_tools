'''
Script to add Q1 and Q3 as head and tail lines to the Pickup and Delivery trips.
Reads the sheet "PickUp&Deliveries_Q1" and writes in 'PickUp&Deliveries_Q1a' (that must exist)
User must change path and filename at line 9
'''
import xlwings as xw
import pandas as pd

def addActivate(wb, sheetName, template=None):
    if sheetName in [sh.name for sh in wb.sheets]: #if sheet alredy exists, delete it
        wb.sheets[sheetName].delete()
    if template:
        sheet = wb.sheets["Trip_diary_template"].copy(name=sheetName)
    else:
        sheet = wb.sheets.add(sheetName)
    return sheet

filePath = r"D:\TTC\ProjetosAtivos\QFMP\TripDiary\TTS_Routes_trips_v1c_c.xlsx"
pd.set_option('display.max_columns', None)

# Open Excel file and worksheets
wb = xw.Book(filePath)
sheet_db = wb.sheets['TTS_Routes_trips_v1c_a noInter']
#sheet_db = wb.sheets['TTS_Routes_trips_v1c_a_Nirat']
# Create pandas dataframe
df_db = sheet_db.range('A1').expand().options(pd.DataFrame, header=1, index=False).value
df_db["veh_record"] = df_db["Vehicle_ID"].astype(str)+"-"+df_db["RecordID"].astype(str)
max_num_trips = 8
#print(df_db.groupby("Company")['TripID'].agg(max))
#exit()
# goes through every company
for company in df_db.Company.unique():
    #duplicates sheet from template
    sheetname = "Trip_diary_"+company
    sheet_atu = addActivate(wb, sheetname, True)
    # header
    sheet_atu['D12'].value = company
    date_start = df_db.loc[df_db["Company"]==company]['ori_dt'].agg('min').strftime('%d-%m-%Y')
    date_end = df_db.loc[df_db["Company"]==company]['ori_dt'].agg('max').strftime('%d-%m-%Y')
    sheet_atu['D14'].value = date_start+' to '+date_end
    # body
    excel_row=1
    for record in df_db.loc[df_db.Company == company,"veh_record"].unique():
        df_record = df_db.loc[(df_db.Company == company) & (df_db.veh_record == record)]
        if len(df_record) <= max_num_trips:
            for trip in df_record.TripID.unique():
                # Commodity
                sheet_atu['C17'].offset(excel_row,0).value = df_record.iloc[0,14]
                # Package
                sheet_atu['C17'].offset(excel_row,1).value = df_record.iloc[0,15]
                # Dangerous goods
                sheet_atu['C17'].offset(excel_row,2).value = 'No'
                # Oversize
                sheet_atu['C17'].offset(excel_row,3).value = 'No'
                # Overweight
                sheet_atu['C17'].offset(excel_row,4).value = 'No'
                df_trip = df_record.loc[df_record['TripID']==trip]
                #print(df_trip)
                # #trips
                sheet_atu['C17'].offset(excel_row,6).value = df_trip.TripID.agg('count')
                # operator
                sheet_atu['C17'].offset(excel_row,10).value = df_record.iloc[0,16]
                cnt=0
                for index, dfrow in df_trip.iterrows():
                    if cnt == 0:  #if first trip of consigment
                        excel_col = (cnt+2)*6
                        # address
                        sheet_atu['C17'].offset(excel_row,excel_col+0).value = dfrow.ori_coords
                        # start date
                        sheet_atu['C17'].offset(excel_row,excel_col+1).value = "'"+dfrow['ori_dt'].strftime('%Y-%m-%d')
                        # start time
                        sheet_atu['C17'].offset(excel_row,excel_col+2).value = "'"+dfrow['ori_dt'].strftime('%H:%M:%S')
                        # vehicle
                        sheet_atu['C17'].offset(excel_row,excel_col+3).value = dfrow.VehType
                    if cnt == (len(df_trip)-1):  #if last trip of consigment
                        excel_col = (max_num_trips+1)*6
                        # address
                        sheet_atu['C17'].offset(excel_row,excel_col+0).value = dfrow.dest_coord
                        # arrival date
                        sheet_atu['C17'].offset(excel_row,excel_col+1).value = "'"+dfrow['dest_dt'].strftime('%Y-%m-%d')
                        # arrival time
                        sheet_atu['C17'].offset(excel_row,excel_col+2).value = "'"+dfrow['dest_dt'].strftime('%H:%M:%S')
                    else: # (cnt != 0) and (cnt != (len(df_trip)-1)):
                        excel_col = (cnt+3)*6
                        # address
                        sheet_atu['C17'].offset(excel_row,excel_col+0).value = dfrow.dest_coord
                        # arrival date
                        sheet_atu['C17'].offset(excel_row,excel_col+1).value = "'"+dfrow['dest_dt'].strftime('%Y-%m-%d')
                        # arrival time
                        sheet_atu['C17'].offset(excel_row,excel_col+2).value = "'"+dfrow['dest_dt'].strftime('%H:%M:%S')
                        # operation
                        if dfrow['TripStopDest'] == 99:
                            sheet_atu['C17'].offset(excel_row,excel_col+3).value = 'Load'
                        else:
                            sheet_atu['C17'].offset(excel_row,excel_col+3).value = 'Unload'
                    cnt+=1
                excel_row += 1

