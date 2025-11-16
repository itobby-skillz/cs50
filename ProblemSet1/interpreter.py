x,y,z = input("Expression: ").strip().split(" ")
a, b = int(x), int(z)
match y:
    case "+":
        print(float(a + b))
    case "-":
        print(float(a - b))
    case "*":
        print(float(a * b))
    case "/":
        print(f"{float(a/b):.1f}")


