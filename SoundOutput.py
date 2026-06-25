from picozero import Speaker

class SoundOutput():
    
    def __init__(self):
        self.speaker = Speaker(9)

    def play(self, frequency, duration=0.5):
        self.speaker.play(frequency, duration)

