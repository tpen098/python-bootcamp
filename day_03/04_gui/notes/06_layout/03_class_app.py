from guizero import App, PushButton, Text


class CounterApp:
    def __init__(self):
        self.app = App(title="Counter", width=200, height=150)
        self.count = Text(self.app, text="0", size=32)
        PushButton(self.app, text="+", command=self.increment)

    def increment(self):
        self.count.value = int(self.count.value) + 1

    def run(self):
        self.app.display()


def main():
    application = CounterApp()
    application.run()


if __name__ == "__main__":
    main()
