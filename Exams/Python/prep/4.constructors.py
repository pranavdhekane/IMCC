class Session:
    def __init__(self, user):
        self.user = user
        print(f"Session started for {self.user}")

    def __del__(self):
        print(f"Session ended for {self.user}")

A = Session("A")
B = Session("B")
del A