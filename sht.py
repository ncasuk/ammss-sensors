#!/usr/bin/env python

import board
import busio
import adafruit_sht31d

# Set up I2C
i2c = busio.I2C(board.SCL, board.SDA)

# Create sensor object
sensor = adafruit_sht31d.SHT31D(i2c, address=0x44)

# Read values
temperature = sensor.temperature
humidity = sensor.relative_humidity

print(f"Temperature: {temperature:.2f} °C")
print(f"Humidity: {humidity:.2f} %")
