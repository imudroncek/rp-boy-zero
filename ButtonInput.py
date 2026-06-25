from picozero import Button

class ButtonInput:
    
    def callback():
        pass
    
    def __init__(self):
        # self.a = InputButton("Button A", Button(4))
        # self.b = InputButton("Button B", Button(3))
        self.a = InputButton("Button A", Button(18))
        self.b = InputButton("Button B", Button(19))
        # self.start = InputButton("Start", Button(5))
        # self.select = InputButton("Select", Button(6))
        self.start = InputButton("Start", Button(20))
        self.select = InputButton("Select", Button(21))
        self.up = InputButton("D-Pad Up", Button(28))
        self.down = InputButton("D-Pad Down", Button(26))
        self.left = InputButton("D-Pad Left", Button(27))
        self.right = InputButton("D-Pad Right", Button(29))
        self.zl = InputButton("Button ZL", Button(14))
        self.zr = InputButton("Button ZR", Button(8))

class InputButton:

    def __init__(self, name, physical_button):
        self.name = name
        self.physical_button = physical_button