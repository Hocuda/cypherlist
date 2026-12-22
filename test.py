from machine import Pin, I2C
import ssd1306

i2c = I2C(scl=machine.Pin(1), sda=machine.Pin(0), freq=40000)


def init_oled():
    global oled
    oled_width = 128
    oled_height = 64
    oled = ssd1306.SSD1306_I2C(oled_width, oled_height, i2c)
    oled.contrast(100)
    oled.invert(0)
    oled.rotate(True)
    oled.fill(0)
    
def scan_devices():
  print('Scan i2c bus...')
  devices = i2c.scan()

  if len(devices) == 0:
      print("No i2c device !")
  else:
      print('i2c devices found:',len(devices))
      for device in devices:  
          print("Decimal address: ",device," | Hexa address: ",hex(device))
      init_oled()
      return True

if scan_devices():
    oled.rect(0, 0, 128, 64, 1) # screen wide rect
    
    oled.fill_rect(2, 20, 30, 30, 1)
    oled.vline(15, 0, 40, 0)

    oled.show()
