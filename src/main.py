def calcular_total_con_propina(monto_cuenta: float, porcentaje_propina: float, personas: int) -> tuple[float, float, float]:
    propina = monto_cuenta * (porcentaje_propina / 100)
    total = monto_cuenta + propina
    por_persona = total / personas
    return propina, total, por_persona


def solicitar_float(mensaje: str) -> float:
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("Por favor, ingresa un número válido mayor o igual a 0.❌😒")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Debes ingresar un número.❌😒")


def solicitar_int(mensaje: str) -> int:
    while True:
        try:
            valor = int(input(mensaje))
            if valor <= 0:
                print("Por favor, ingresa un número entero mayor a 0.❌😒")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Debes ingresar un número entero.❌✖️")


def main() -> None:
    print("=" * 40)
    print("      CALCULADORA DE PROPINAS")
    print("=" * 40)

    monto_cuenta = solicitar_float("Ingresa el monto total de la cuenta:🤑 ")
    porcentaje_propina = solicitar_float("Ingresa el porcentaje de propina (%):😎💵 ")
    personas = solicitar_int("¿Entre cuántas personas se divide?:🤷‍♂️🤷‍♀️👥 ")

    propina, total, por_persona = calcular_total_con_propina(
        monto_cuenta, porcentaje_propina, personas
    )

    print("\n--- RESULTADO ---")
    print(f"Propina: ${propina:.2f}")
    print(f"Total a pagar: ${total:.2f}")
    print(f"Total por persona: ${por_persona:.2f}")
    
    print("\nSi te resultó útil, visita mi portfolio con más proyectos:")
    print("https://dax-adorno.github.io/")


if __name__ == "__main__":
    main()