#!/usr/bin/env python
import subprocess
import os
import csv
import pandas as pd
import matplotlib.pyplot as plt
#------parameters in python-------
node=20
#---------------------------------

#------start sac------------------
sac_script = '''
*-------------------------------
*      parameters
*-------------------------------
setbb   dir_seis    sac_out_Nwave
setbb   dir_infs    ../../Infrasound/OSE
setbb   node        20

*-------------------------------
*      cut seismic waveforms
*-------------------------------
r %dir_seis%/XO.1%node%..DPZ.*
ppk
setbb Narrival &1,AMARKER
evaluate to cut0 %Narrival-3
evaluate to cut1 %Narrival+3

r %dir_seis%/XO.1%node%..DP1.* %dir_seis%/XO.1%node%..DP2.*  %dir_seis%/XO.1%node%..DPZ.*
color on inc
cut %cut0 %cut1
r
w %dir_seis%/1%node%.DP1.sac %dir_seis%/1%node%.DP2.sac %dir_seis%/1%node%.DPZ.sac
cut off

*-------------------------------
*      put the begin time az 0 
*-------------------------------
r %dir_seis%/1%node%.DP1.sac %dir_seis%/1%node%.DP2.sac %dir_seis%/1%node%.DPZ.sac
synchronize
write over
p1
 
*---------------------------------------------
*       add the infrasound wave to the plot 
*---------------------------------------------
r %dir_infs%/A%node%.sac
ppk
setbb Narrival &1,AMARKER
evaluate to cut0 %Narrival-3
evaluate to cut1 %Narrival+3
cut %cut0 %cut1
r
w %dir_infs%/A%node%_plot.sac
cut off

*-------------------------------
*      put the begin time az 0 
*-------------------------------
r %dir_infs%/A%node%_plot.sac
synchronize 
write over

*-----------plot the seismic and acoustic together-----------
r %dir_seis%/1%node%.DP1.sac %dir_seis%/1%node%.DP2.sac %dir_seis%/1%node%.DPZ.sac %dir_infs%/A%node%_plot.sac
p1

saveimg %node%_seismoacoustic.pdf
quit
'''
#---------------end sac------------------

result = subprocess.run(['sac'], input=sac_script, text=True, capture_output=True)
print(result.stdout)
# show the img saved on sac
file_path = f'{node}_seismoacoustic.pdf'
subprocess.Popen(['open', file_path])


