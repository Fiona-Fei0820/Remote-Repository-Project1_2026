from gpiozero import LED, Button
from time import sleep
from random import uniform

led = LED(4)
left_button = Button(14)
right_button = Button(15)

left_name = input("Left player name: ")
right_name = input("Right player name: ")
print("Game ready! Don't press when the light is on. Press as soon as it goes off!")

led.on()
sleep(uniform(5, 10))
led.off()

def pressed(button):    
 if button.pin.number == 14:        
  print(left_name + " wins!")    
 else:        
  print(right_name + " wins!")    
 exit()

left_button.when_pressed = pressed
right_button.when_pressed = pressed
