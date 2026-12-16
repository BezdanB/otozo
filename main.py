from machine import Pin, ADC
import time

# Lábak beállítása
szonda_tap = Pin(22, Pin.OUT)   # Kapcsolt 3.3V a grafitrudaknak 
szenzor = ADC(Pin(26))          # GP26 analóg bemenet
motor = Pin(15, Pin.OUT)        # GP15 tranzisztor vezérlése
belso_led = Pin("LED", Pin.OUT) # Belső LED 


SZARAZSAG_KUSZOB = 22000


szonda_tap.value(0)
motor.value(0)
belso_led.value(0)

while True:
     # Grafit rud szenzor mérés
    szonda_tap.value(1)
    time.sleep_ms(10)                  # 10 ms várakozás
    nedvesseg_ertek = szenzor.read_u16()
    szonda_tap.value(0)

    print(f"Mért nyers érték: {nedvesseg_ertek}")

    # KEll-e öntözni
    if nedvesseg_ertek < SZARAZSAG_KUSZOB:
        print("Ontozes eliditsa")
        
        belso_led.value(1)   # LEd Világit
        motor.value(1)       # motor idul
        
        time.sleep(2)        # 2 másodpercig locsolás
        
        motor.value(0)       # motor leállitása
        belso_led.value(0)   # led kipacsol
        
        print("Ontozes kesz.")
        time.sleep(10)       # várakozás a viz fölbeszivargashoz 10 másodperc
    else:
        print("A föld vizes")
        time.sleep(5)        # várokozás 5 másodperc újra mérünk