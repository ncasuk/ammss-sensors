#!/usr/bin/env python

import board
import busio
import adafruit_bmp280

# Set up I2C
i2c = busio.I2C(board.SCL, board.SDA)

# Create sensor object
bmp280 = adafruit_bmp280.Adafruit_BMP280_I2C(i2c)

# Set sea level pressure (optional, for altitude calculations)
bmp280.sea_level_pressure = 1013.25  

print(f"Temperature: {bmp280.temperature:.2f} °C")
print(f"Pressure: {bmp280.pressure:.2f} hPa")
print(f"Altitude: {bmp280.altitude:.2f} m")
