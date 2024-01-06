
###############################################################
#      plot Golay array stations
#      By Sonia
#      Jan 2, 2024
###############################################################
import os
import pygmt
import pandas as pd
import numpy as np
# ##################################
# #         Setting 
# ##################################
pygmt.config(MAP_FRAME_TYPE="fancy")
pygmt.config(FORMAT_GEO_MAP="ddd")

# ##################################
# #         Variables 
# ##################################
fig = pygmt.Figure()
topo_cmap = 'elevation'
beta_cmap = 'red2green'
trig_cmap = 'buda'
main_projection = 'M10c'
inset_projection = 'M4/3c'

##################################
#         Load data
##################################
data = pd.read_csv('coordinates.csv', delim_whitespace=False)
data[ ['longitude', 'latitude', 'Elev'] ] = data['Coordinates'].str.split(',', expand=True)
#drop the original column
data.drop(columns='Coordinates', inplace=True)
#convert the columns to numeric
data[ ['longitude', 'latitude', 'Elev'] ] = data[ ['longitude', 'latitude', 'Elev'] ].apply(pd.to_numeric)
print(data)

'''
print('the way does not work in a for loop:', data.loc[29, ['sta_code']])
print('the correct way in a for loop:', data.sta_code[29])
print(data)
'''
region = [
    data.longitude.min() - 0.001,
    data.longitude.max() + 0.0015,
    data.latitude.min() - 0.003,
    data.latitude.max() + 0.001,
]
##################################
#           Topography
##################################
fig.basemap(
        region = region,
        projection = main_projection,
        frame ='a0.5f0.0005' #a:annotation - f:whiteblack 
)
fig.coast(
    region = region,
   # borders = ["1/0.7p,black", "2/0.7p,black"],
    borders=[2],
    shorelines="1/thin",
    resolution = 'i'
)

##################################
#           plot data
##################################
fig.plot(
	x=data.longitude,
	 y=data.latitude,
	 style="i0.3c",
	 fill="blue",
)

##################################
#           Inset 
##################################
with fig.inset(
        position="jBL+o0.1c",
        box="+gwhite+p1p",
        region=[-130, -70, 20, 55],
        projection=inset_projection,
    ):
    fig.coast(
            borders=[1, 2],
            shorelines="1/thin",
            dcw="US+gBISQUE2+p0.2p",
    )
    rectangle = [
            [region[0],
             region[2], 
             region[1], 
             region[3]]
    ]
    fig.plot(
            data=rectangle, 
            style="r+s", 
            pen="1.5,black"
    )
##################################
#           Text 
##################################
x, y, st_name = data.longitude, data.latitude, data.Name
for lon, lat, name in zip(x, y, st_name):
    fig.text(x=lon, y=lat-0.0002, text=name, font="7p")

'''
##################################
#     plot the location of
#    Arbuckle wells in Oklahoma
##################################
mat = loadmat('data/OK/OK_well_mo424.mat')
#this mat is a dic containing different shapes. So, first stack them horizontally with np.hstack and then load them into pandas
well = pd.DataFrame(np.hstack((mat['aLat'], mat['aLon'])))
well.columns = ['Lat', 'Lon']
print(well)

fig.plot(
    x = well.Lon,
    y = well.Lat,
    style = "i0.2c",
    fill = 'blue',
    pen = "black",
    transparency=80,
#    label = 'well'
)
# !!! ploting wells before the 3D data was giving nothig
# I put it at the end of the script and it worked :/
#-----------------------------------
'''
##################################
#           Legend
##################################
with open("legend.txt", "w") as f:
    f.write("S 0.2c i 0.25c blue@30 0.2p 0.5c Seismic Node \n")
    f.write("G 0.2c \n") #adds the space between the two lines
    f.write("S 0.2c t 0.55c white 0.4p 0.5c Microphone \n")
fig.legend(
        spec = "legend.txt",
        position = "JBR+jBR+o0.2c",
        box = '+gwhite+p0.5p',
       # transparency = 30,
        )
os.remove("legend.txt")

fig.show(method='external')
fig.savefig("Osiris_Golay_Array.png")
#-------------------------------
import datetime
today = datetime.datetime.today()
print(f"{today:%B %d, %Y}")
