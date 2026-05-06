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

filename_suffix = '-combined-sensor.csv'

while True: #an indefinite loop

    # also look at the datetime.strftime() function - .isoformat() is a shorthand.
    # Creates a output file with the current date in the name
    currentdate = dt.datetime.now(dt.timezone.utc).isoformat()[0:10]
    outfilename = currentdate + filename_suffix

    # open with mode 'a' as then it will Append to an existing file or create it if it's not there
    with open(outfilename, 'a') as csvoutfile:
        # again the dialect='excel' bit is shorthand. It sets the format of the output file to a commonly-used format 
        # (i.e. the one Microsoft Excel expects) You could customise this for different applications,
        # although many applications will import Excel-style CSV files correctly.
        outwriter = DictWriter(csvoutfile, dialect='excel', fieldnames=['timestamp', 'temp_aht', 'humidity', 'temp_bmp', 'pressure'] )

        print('Logging data to {}'.format(outfilename,))

        outwriter.writeheader()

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

