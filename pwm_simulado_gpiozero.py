titulo = """ 
#########################################
pwm simulado con gpiozero 
tutorial de rlm77 electronica en youtube
#########################################
"""
print(titulo)

from time import sleep
from gpiozero import PWMLED
from colorama import Fore, Back, Style

#variables
contador = 0
duty_de_pwm = 0.0
retardo = 1

led1= PWMLED( 21, active_high = True, initial_value = duty_de_pwm, frequency = 500) #pin

while True:
    #incrementa
    contador = 0
    for contador in range(20):
        print(Fore.GREEN, f"Iteracion {contador}", Fore.RED, f"Valor PWM gpiozero {duty_de_pwm}", Style.RESET_ALL)
        led1.value = duty_de_pwm
        duty_de_pwm += 0.05
        duty_de_pwm = round(duty_de_pwm, 2) #redondea a dos decimales
        sleep(retardo)
    
    contador = 0
    for contador in range(20):
        print(Fore.GREEN, f"Iteracion {contador}", Fore.RED, f"Valor PWM gpiozero {duty_de_pwm}", Style.RESET_ALL)
        led1.value = duty_de_pwm
        duty_de_pwm -= 0.05
        duty_de_pwm = round(duty_de_pwm, 2) #redondea a dos decimales
        sleep(retardo)
