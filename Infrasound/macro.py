#!/usr/bin/env python
import subprocess
import os
import csv
from bs4 import BeautifulSoup
import zipfile
from xml.dom import minidom
import pandas as pd

#----------------------------------------------------------
#                 convert kmz to csv 
#----------------------------------------------------------
# Convert kmz to kml
def kmz_to_kml(fname):
    zf = zipfile.ZipFile(fname,'r')
    for fn in zf.namelist():
        if fn.endswith('.kml'):
            content = zf.read(fn)
            xmldoc = minidom.parseString(content)
            out_name = (fname.replace(".kmz",".kml")).replace("\\","/")
            out = open(out_name,'w')
            out.writelines(xmldoc.toxml())
            out.close()
        else:
            print("no kml file")
if __name__ == "__main__":
    fname = r"Osiris_Golay_Array.kmz"
    kmz_to_kml(fname)

# Open the KML file and read its contents
with open("Osiris_Golay_Array.kml", "r") as infile:
    contents = infile.read()
# Parse the KML using BeautifulSoup
soup = BeautifulSoup(contents, 'xml')
# Find all placemarks in the KML
placemarks = soup.find_all("Placemark")
# Create a list to store coordinates and names
data = []
# Iterate through each placemark and extract coordinates and name
for placemark in placemarks:
    name = placemark.find("name").text.strip()
    coordinates = placemark.find("coordinates").text.strip()
    data.append([name, coordinates])
# Write the data to a CSV file
csv_file_path = "coordinates.csv"
with open(csv_file_path, mode="w", newline="", encoding="utf-8") as csvfile:
    # Create a CSV writer
    csv_writer = csv.writer(csvfile)
    # Write the header
    csv_writer.writerow(["Name", "Coordinates"])
    # Write the data
    csv_writer.writerows(data)
print(f"Coordinates have been saved to {csv_file_path}")
#----------------------------------------------------------
#                 rename sacfiles
#----------------------------------------------------------
def rename_files():
    #directory_path = "OSE"  
    directory_path = "OSW"  
# In parfile_OSE.txt, refchan and channel are consistent. So, ch? is the same as in the
# OSE array in NV. So, CH1=A20, CH2=A5, CH3=A6, CH4=A4.
    file_name_mapping = {
        #"OR.OSE..CH1.D.2023.264.171159.SAC": "A20.sac",
        #"OR.OSE..CH2.D.2023.264.171159.SAC": "A5.sac",
        #"OR.OSE..CH3.D.2023.264.171159.SAC": "A6.sac",
        #"OR.OSE..CH4.D.2023.264.171159.SAC": "A4.sac",
        "OR.OSW..CH1.D.2023.265.191308.SAC": "A19.sac",
        "OR.OSW..CH2.D.2023.265.191308.SAC": "A17.sac",
        "OR.OSW..CH3.D.2023.265.191308.SAC": "A16.sac",
        "OR.OSW..CH4.D.2023.265.191308.SAC": "A18.sac",
    }

    for old_name, new_name in file_name_mapping.items():
        old_path = os.path.join(directory_path, old_name)
        new_path = os.path.join(directory_path, new_name)
        try:
            os.rename(old_path, new_path)
            print(f'Renamed: {old_path} to {new_path}')
        except FileNotFoundError:
            print(f"File not found: {old_path}")

#ensures that the code inside the if block is executed only when the script is run directly, not when it is imported as a module into another script.
if __name__ == "__main__":
    rename_files()
#----------------------------------------------------------
#                 calculate the dist between stations
#----------------------------------------------------------
df = pd.read_csv('coordinates.csv', delim_whitespace=False)
# split the Coordinates columns based on ,
df[ ['Lon', 'Lat', 'Elev'] ] = df['Coordinates'].str.split(',', expand=True)
# drop the Coordinates column
df.drop(columns=['Coordinates'], inplace=True)
# convert the numbers to numeric
df[ ['Lon', 'Lat', 'Elev'] ] = df[ ['Lon', 'Lat', 'Elev'] ].apply(pd.to_numeric)
# the station names to keep
desired_st = ['A20', 'A4', 'A5', 'A6', 'A19', 'A16', 'A17', 'A18']
df = df[df['Name'].isin(desired_st)]
df.reset_index(inplace=True)
print(df)
# calculate the distance between the reference station (A20) and others
x1 = df['Lon'][7]
y1 = df['Lat'][7]
X = []
Y = []
for i in range(len(df)):
	x2 = df['Lon'][i]
	y2 = df['Lat'][i]
	x = (x2-x1)*111
	X.append(x)
	y = (y2-y1)*111
	Y.append(y)
print(X)
print(Y)
# add the X and Y to the df
df.insert(5, "USER7", [X[0], X[1], X[2], X[3], X[4], X[5], X[6], X[7]], True)
df.insert(6, "USER8", [Y[0], Y[1], Y[2], Y[3], Y[4], Y[5], Y[6], Y[7]], True)
print('new column\n', df)

df.to_csv('coordinates_USER78.csv', sep=" ", header=True)


#sac_script = '''
#*-----------------------
#*  add user7/8 to header
#*-----------------------
#r OSE/A20.sac OSE/A19.sac
#*lh lat lon
#*setbb y1 &1,lon
#*setbb y2 &2,lon
#*setbb x1 &1,lat
#*setbb x2 &2,lat
#*setbb y (%y1-%y2)
#*setbb x (%x1-%x2)
#*getbb x
#quit
#'''

#result = subprocess.run(['sac'], input=sac_script, text=True, capture_output=True)
#print(result.stdout)

