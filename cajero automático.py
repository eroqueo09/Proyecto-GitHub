saldo_inicial = float(input("Ingrese su saldo inicial: "))

while True:
    print("\n=== Cajero Automático ===")
    print("1. Depositar dinero")
    print("2. Retirar dinero")
    print("3. Consultar saldo")
    print("4. Salir")
    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            deposito = float(input("Ingrese el monto a depositar: "))
            saldo_inicial += deposito
            print("Depósito realizado")
            input("\nPresione ENTER para volver al menú...")

        case "2":
            retiro = float(input("Ingrese el monto a retirar: "))
            if retiro <= saldo_inicial:
                saldo_inicial -= retiro
                print("Retiro exitoso")
            else:
                print("Fondos insuficientes.")
            input("\nPresione ENTER para volver al menú...")

        case "3":
            print("Su saldo actual es:", saldo_inicial)
            input("\nPresione ENTER para volver al menú...")

        case "4":
            print("Gracias por usar el cajero. ¡Hasta pronto!")
            break

        case _:
            print("Opción no válida. Intente de nuevo.")
            input("\nPresione ENTER para volver al menú...")
