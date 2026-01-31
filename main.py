import CalcEngine
import CalcMode

def request_numbers() -> list[int]:
    number1 = int(input("Enter your first number: "))
    number2 = int(input("Enter your second number: "))

    return [number1, number2]

def main():
    while True:

        print("===SIMPLE CLACULATOR===")

        print("1) ADDITION \n 2) SUBTRACTION \n 3) MULTIPLICATION \n 4) DIVISION")

        choice: int = int(input("Enter your choice: "))
        response: list[int] = request_numbers()
        engine: CalcEngine = CalcEngine.CalcEngine(choice, response[0], response[1])
        result: int = engine.calculate()
        print("Result: ", result)

if __name__ == "__main__":
    main()
