# Very basic LED circuit using conductive/non-conductive thread to form circuit 
from machine import Pin
import time

# Set up button on GP16 with Pull Down
button = Pin("GP15",Pin.IN, Pin.PULL_DOWN)

# Set up the LED thru knitted circuit 
led = Pin("GP16",Pin.OUT)

def status():
  led.value( not led.value())
  time.sleep(0.25)
  
while True:
  status()
   

