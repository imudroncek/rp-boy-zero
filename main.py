from machine import Pin, I2C, RTC
from lib.sh1107 import SH1107_I2C
import time
from core.ScreensHelper import ScreensHelper
from core.CountScreen import CountScreen
from core.MainScreen import MainScreen
from core.InvaderScreen import InvaderScreen
from core.PauseScreen import PauseScreen
from ButtonInput import ButtonInput
from SoundOutput import SoundOutput
from core.Menu import Menu, MenuItem
import asyncio

TARGET_FPS = 15
#TARGET_FPS = 30
FRAME_TARGET_MS = 1000 / TARGET_FPS

def callback():
    pass

async def main():
    rtc = RTC()
    rtc.datetime((2025, 1, 28, 0, 0, 0, 0, 0))
    i2cDisplay = I2C(0, sda=Pin(0), scl=Pin(1) ,freq=400000)
    #i2cDisplay = I2C(0, sda=Pin(0), scl=Pin(1) ,freq=2000000)
    width = 128 #128, 64, 64
    height = 128 #64, 48, 32
    display = SH1107_I2C(width, height, i2cDisplay, rotate=270, address=0x3c)
    piezo = SoundOutput()
    #piezo.play(523, 0.5)
  
    screensHelper = ScreensHelper()

    buttonInput = ButtonInput()
    mainMenu = Menu([MenuItem("Counter", screen_class=CountScreen), MenuItem("Invader", screen_class=InvaderScreen)])
    mainScreen = MainScreen(width, height, display, buttonInput, screensHelper, mainMenu, "Main Menu")
    pauseScreen = PauseScreen(width, height, display, buttonInput, screensHelper, "Pause", mainScreen)

    screensHelper.set_pause_screen(pauseScreen)

    screensHelper.set_active_screen(mainScreen)
    screensHelper.get_active_screen().init()
    screensHelper.get_active_screen().activate()

    while True:
        frame_start = time.ticks_ms()
        
        screensHelper.get_active_screen().render()
        
        frame_duration = time.ticks_diff(time.ticks_ms(), frame_start)
        if frame_duration < FRAME_TARGET_MS:
            sleep_time = FRAME_TARGET_MS - frame_duration
            await asyncio.sleep_ms(int(sleep_time))
        else:
            print(f"Warning: Frame dropped! Took {frame_duration}ms")
    
asyncio.run(main())
    
