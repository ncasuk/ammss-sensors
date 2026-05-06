#!/usr/bin/env python

import board
import busio
import adafruit_ahtx0
import adafruit_bmp280
#this is renamed for brevity
import datetime as dt
import time
from csv import DictWriter

# Set up I2C
i2c = busio.I2C(board.SCL, board.SDA)

# Create sensor objects
aht20 = adafruit_ahtx0.AHTx0(i2c)
bmp280 = adafruit_bmp280.Adafruit_BMP280_I2C(i2c)

''' it is good practice to keep settings like this in variables. If you were writing a more complex program, 
you could then re-use it and only need to change it in one place, or you could easily add a wrapper using the
`argparse` module to set it at runtime.'''
filename_suffix = '-combined-sensor.csv'

while True: #an indefinite loop

    '''also look at the `datetime.strftime()` function - `isoformat()` is a shorthand.
    Creates a output file with the current date in the name
    
    All the datetimes in this file are set to UTC. This prevents discontinuities when the clocks change. UTC does
    occasionally have "leap seconds" added which woudld result in short gaps.
    if we were logging at sub-second frequency, we might instead use International Atomic Time (TAI), 
    but the standard `datetime` module doesn't cover that.'''
    currentdate = dt.datetime.now(dt.timezone.utc).isoformat()[0:10]
    outfilename = currentdate + filename_suffix

    # open with mode 'a' as then it will Append to an existing file or create it if it's not there
    with open(outfilename, 'a') as csvoutfile:
        ''' again the `dialect='excel'` bit is shorthand. It sets the format of the output file to a commonly-used format 
        (i.e. the one Microsoft Excel expects) As we are just logging numbers here, it probably doesn't matter, but
        as it is easy to set you might as well. You could customise the output format for different applications,
        although many applications will import Excel-style CSV files correctly. '''
        outwriter = DictWriter(csvoutfile, dialect='excel', fieldnames=['timestamp', 'temp_aht', 'humidity', 'temp_bmp', 'pressure'] )

        print('Logging data to {}'.format(outfilename,))

        # tell() gives the current file position (the end of the file in append mode)
        if csvoutfile.tell() == 0: #i.e. the file is newly-created
            # put in some headers
            outwriter.writeheader()

        # try/except is a way of gracefully handling "exceptions", in this case someone manually halting the logger.
        try:
            while dt.datetime.now(dt.timezone.utc).isoformat()[0:10] == currentdate: #breaks loop when a new file is needed
                #get readings
                outdata = {
                    'temp_aht': aht20.temperature,
                    'humidity': aht20.relative_humidity,
                    'temp_bmp':  bmp280.temperature,
                    'pressure': bmp280.pressure,
                    'timestamp': dt.datetime.now(dt.timezone.utc).isoformat(),
                }

                outwriter.writerow(outdata)
                csvoutfile.flush()
                # Wait 1 second as 1 reading per second is probably enough
                time.sleep(1)
        except KeyboardInterrupt:
            print('Logging manually stopped at {}'.format(dt.datetime.now(dt.timezone.utc).isoformat()))

