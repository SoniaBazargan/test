from obspy.core import read
import numpy as np
import matplotlib.pyplot as plt

channels = read('OSE/OSE_CH1.sac')
channels += read('OSE/OSE_CH2.sac')
channels += read('OSE/OSE_CH3.sac')
channels += read('OSE/OSE_CH4.sac')
t0 = channels[0].stats.starttime
channels.plot(size=(800,400),starttime=t0+250437, endtime=t0+250441)

channels = read('OSW/OSW_CH1.sac')
channels += read('OSW/OSW_CH2.sac')
channels += read('OSW/OSW_CH3.sac')
channels += read('OSW/OSW_CH4.sac')
t0 = channels[0].stats.starttime
channels.plot(size=(800,400),starttime=t0+156768, endtime=t0+156772)
