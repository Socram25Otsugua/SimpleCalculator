import CalcMode

class CalcEngine:
    mode: CalcMode
    number1: int
    number2: int

    def __init__(self, mode: CalcMode, number1: int, number2: int):
        self.mode = mode
        self.number1 = number1
        self.number2 = number2

    def calculate(self):
        match self.mode:
            case 1:
                return self.number1 + self.number2
            case 2:
                return self.number1 - self.number2
            case 3:
                return self.number1 * self.number2
            case 4:
                return self.number1 / self.number2

        return None