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
    
    # lock 
    oled.fill_rect(5, 34, 25, 25, 1) #base of the lock
    oled.fill_rect(8, 15, 4, 20, 1) 
    oled.fill_rect(23, 15, 4, 20, 1)
    oled.fill_rect(10, 13, 15, 4, 1)
    # oled.vline(15, 0, 40, 0)
    
    # keyhole
    oled.fill_rect(15, 42, 5, 5, 0)
    oled.fill_rect(16, 41, 3, 10, 0)
    oled.fill_rect(14, 43, 7, 3, 0)

    oled.text('CypherList', 38, 12, 1)
    oled.text('by hocuda', 38, 24, 1)
    oled.text('', 38, 26, 1)
    oled.text('ver0.0.1', 38, 50, 1)
    oled.show()
