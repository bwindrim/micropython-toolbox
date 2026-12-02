from machine import Pin, I2C
import sh1106
from time import sleep

i2c = I2C(scl=Pin(13), sda=Pin(12), freq=400000)
display = sh1106.SH1106_I2C(128, 64, i2c, None, 0x3c, rotate=180)
display.sleep(False)
for i in range(10001):
    display.fill(0)
    display.text(f"Testing {i}", 0, 0, 1)
    display.show()
    sleep(1)
