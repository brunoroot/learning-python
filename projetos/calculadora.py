"""
Calculadora simples em Python

Projeto de estudo para praticar funções, condições e entrada do usuário.
"""


def somar(a: float, b: float) -> float:
    return a + b


def subtrair(a: float, b: float) -> float:
    return a - b


def multiplicar(a: float, b: float) -> float:
    return a * b


def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b


def main() -> None:
    print("=== Calculadora Simples ===")
    print("Operações disponíveis: +, -, *, /")

    try:
        num1 = float(input("Digite o primeiro número: "))
        operacao = input("Digite a operação (+, -, *, /): ").strip()
        num2 = float(input("Digite o segundo número: "))

        if operacao == "+":
            resultado = somar(num1, num2)
        elif operacao == "-":
            resultado = subtrair(num1, num2)
        elif operacao == "*":
            resultado = multiplicar(num1, num2)
        elif operacao == "/":
            resultado = dividir(num1, num2)
        else:
            print("Operação inválida.")
            return

        print(f"\nResultado: {resultado}")

    except ValueError as e:
        print(f"Erro: {e}")


if __name__ == "__main__":
    main()
