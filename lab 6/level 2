class OptionalBox:
    def __init__(self, value):
        self.value = value

    def map(self, func):
        if self.value is None:
            return OptionalBox(None)

        return OptionalBox(func(self.value))
