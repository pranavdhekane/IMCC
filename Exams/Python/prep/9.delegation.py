class Speaker:
    def play_sound(self):
        print("Playing audio...")

class Laptop:
    def __init__(self):
        self.speaker = Speaker()

    def watch_movie(self):
        self.speaker.play_sound()

l = Laptop()
l.watch_movie()