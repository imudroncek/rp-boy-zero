from machine import Pin, I2C, RTC
from lib.sh1107 import SH1107_I2C
import time
from core.ScreensHelper import ScreensHelper
from core.CountScreen import CountScreen
from core.MainScreen import MainScreen
from core.InvaderScreen import InvaderScreen
from core.PauseScreen import PauseScreen
from core.OptionsScreen import OptionsScreen
from ButtonInput import ButtonInput
from SoundOutput import SoundOutput
from core.Menu import Menu, MenuItem
from Options import Options
import asyncio
import framebuf

#TARGET_FPS = 10
TARGET_FPS = 25
FRAME_TARGET_MS = 1000 / TARGET_FPS

def callback():
    pass

async def main():
    options = Options()
    options.load()
    rtc = RTC()
    rtc.datetime((2025, 1, 28, 0, 0, 0, 0, 0))
    #i2cDisplay = I2C(0, sda=Pin(0), scl=Pin(1) ,freq=400000)
    i2cDisplay = I2C(0, sda=Pin(0), scl=Pin(1) ,freq=2500000)
    width = 128 #128, 64, 64
    height = 128 #64, 48, 32
    display = SH1107_I2C(width, height, i2cDisplay, rotate=270, address=0x3c)
    #display.contrast(0x10) # Keep it low to minimize column current bleed
    canvas_buffer = bytearray(width * height // 8)
    canvas = framebuf.FrameBuffer(canvas_buffer, width, height, framebuf.MONO_VLSB)
    piezo = SoundOutput()

    if (options.startup_beep):
        piezo.play(523, 0.5)
  
    screensHelper = ScreensHelper()

    buttonInput = ButtonInput()
    mainScreen = MainScreen(width, height, display, canvas, buttonInput, screensHelper, "Main Menu")
    pauseScreen = PauseScreen(width, height, display, canvas, buttonInput, screensHelper, "Pause", mainScreen)
    optionsScreen = OptionsScreen(width, height, display, canvas, buttonInput, screensHelper, options, "Options", mainScreen)

    mainMenu = Menu([
        MenuItem("Counter", screen_class=CountScreen),
        MenuItem("Invader", screen_class=InvaderScreen),
        MenuItem("Options", screen_instance=optionsScreen)
    ])

    mainScreen.set_main_menu(mainMenu)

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
    
