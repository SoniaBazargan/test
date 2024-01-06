2023-09-27 10:13:10 - INFO - rt2ms program starting
2023-09-27 10:13:10 - DEBUG - ['/Users/steve/opt/miniconda3/envs/passoft3/bin/rt2ms', '-d', 'RAW', '-e'] - v2020.345 - Python:3.8.0 | packaged by conda-forge | (default, Nov 22 2019, 05:02:59) 
[Clang 9.0.0 (tags/RELEASE_900/final)]
2023-09-27 10:13:10 - DEBUG - CWD: /Users/steve/Eureka/DATA
2023-09-27 10:13:10 - INFO - Version: 2020.345
2023-09-27 10:13:10 - INFO - Generating parameter file using rt2ms in 'exploratory mode'!
2023-09-27 10:13:10 - INFO - Gathering parfile information for cf_card_dir: 'RAW'
2023-09-27 10:13:10 - INFO - Invalid channel name found CONT 100 SPCh1. Based on a sampling rate of 100 Hz and a gain of 1, renaming channel as HHZ. Please, make sure this is correct!
2023-09-27 10:13:10 - INFO - Invalid channel name found CONT 100 SPCh2. Based on a sampling rate of 100 Hz and a gain of 1, renaming channel as HH1. Please, make sure this is correct!
2023-09-27 10:13:10 - INFO - Invalid channel name found CONT 100 SPCh3. Based on a sampling rate of 100 Hz and a gain of 1, renaming channel as HH2. Please, make sure this is correct!
2023-09-27 10:13:10 - INFO - Invalid channel name found CONT 100 SPCh4. Based on a sampling rate of 100 Hz and a gain of 1, renaming channel as HH4. Please, make sure this is correct!
2023-09-27 10:13:10 - INFO - Writing parameter file in dir: '/Users/steve/Eureka/DATA' 
2023-09-27 10:13:10 - INFO - Parameter file:
das; refchan; refstrm; netcode; station; channel; samplerate; gain; implement_time
B97F; 1; 1; XX; OSE; HHZ; 100; 1; 2023-09-21T17:00:15.000000Z
B97F; 2; 1; XX; OSE; HH1; 100; 1; 2023-09-21T17:00:15.000000Z
B97F; 3; 1; XX; OSE; HH2; 100; 1; 2023-09-21T17:00:15.000000Z
B97F; 4; 1; XX; OSE; HH4; 100; 1; 2023-09-21T17:00:15.000000Z
2023-09-27 10:13:10 - WARNING - !!! Review and if necessary edit the generated parameter file before running rt2ms in 'conversion' mode !!!
2023-09-27 10:16:16 - INFO - rt2ms program starting
2023-09-27 10:16:16 - DEBUG - ['/Users/steve/opt/miniconda3/envs/passoft3/bin/rt2ms', '-d', 'RAW', '-p', 'parfile.txt', '-o', 'mseedOSE'] - v2020.345 - Python:3.8.0 | packaged by conda-forge | (default, Nov 22 2019, 05:02:59) 
[Clang 9.0.0 (tags/RELEASE_900/final)]
2023-09-27 10:16:16 - DEBUG - CWD: /Users/steve/Eureka/DATA
2023-09-27 10:16:16 - INFO - Version: 2020.345
2023-09-27 10:16:16 - INFO - Parsing parameter file 'parfile.txt'
2023-09-27 10:16:16 - INFO - Parameter file:
das; refchan; refstrm; netcode; station; channel; samplerate; gain; implement_time
B97F; 1; 1; OR; OSE; CH1; 100; 1; 2023-09-21T17:00:15.000000Z
B97F; 2; 1; OR; OSE; CH2; 100; 1; 2023-09-21T17:00:15.000000Z
B97F; 3; 1; OR; OSE; CH3; 100; 1; 2023-09-21T17:00:15.000000Z
B97F; 4; 1; OR; OSE; CH4; 100; 1; 2023-09-21T17:00:15.000000Z
2023-09-27 10:16:16 - INFO - Working on CF card directory: RAW
2023-09-27 10:16:16 - INFO - Parsing and writing state of health information for datalogger number: B97F
2023-09-27 10:16:18 - INFO - Parsing data packets and writing day-long mseed files for datalogger number: B97F
2023-09-27 10:16:18 - INFO - Processing datastream number: 1
2023-09-27 10:16:18 - INFO - Processing data recorded in year 2023 and day 264 
2023-09-27 10:16:19 - INFO - Processing data recorded in year 2023 and day 265 
2023-09-27 10:16:22 - INFO - Processing data recorded in year 2023 and day 266 
2023-09-27 10:16:24 - INFO - Processing data recorded in year 2023 and day 267 
2023-09-27 10:16:26 - INFO - rt2ms ran for 9.979672193527222 s
