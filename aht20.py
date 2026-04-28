#!/usr/bin/env python

import board
import busio
import adafruit_ahtx0

# Set up I2C
i2c = busio.I2C(board.SCL, board.SDA)

# Create sensor object
sensor = adafruit_ahtx0.AHTx0(i2c)

# Read values
temperature = sensor.temperature
humidity = sensor.relative_humidity

print(f"Temperature: {temperature:.2f} °C")
print(f"Humidity: {humidity:.2f} %")
