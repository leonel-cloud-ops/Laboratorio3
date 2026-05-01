def simulador_cajero():
    # Variables iniciales
    saldo = 1000.0
    historial_transacciones = []
    continuar = True

    print("=== SISTEMA DE CAJERO AUTOMÁTICO ===")

    # Bucle principal
    while continuar:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Consultar Saldo")
        print("2. Depositar")
        print("3. Retirar")
        print("4. Ver Historial")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        # Estructura de control
        match opcion:
            case "1":
                print(f"Su saldo actual es: ${saldo:.2f}")

            case "2":
                monto_deposito = float(input("Ingrese el monto a depositar: "))
                if monto_deposito > 0:
                    saldo += monto_deposito
                    historial_transacciones.append(f"Depósito: +${monto_deposito:.2f}")
                    print("Depósito realizado con éxito.")
                else:
                    print("Monto inválido.")

            case "3":
                monto_retiro = float(input("Ingrese el monto a retirar: "))
                # Validación de seguridad
                if monto_retiro > saldo:
                    print("Error: Fondos insuficientes.")
                elif monto_retiro <= 0:
                    print("Error: El monto debe ser mayor a 0.")
                else:
                    saldo -= monto_retiro
                    historial_transacciones.append(f"Retiro: -${monto_retiro:.2f}")
                    print(f"Retiro exitoso. Por favor, tome su dinero.")

            case "4":
                print("\n--- HISTORIAL DE TRANSACCIONES ---")
                if not historial_transacciones:
                    print("No hay movimientos registrados.")
                else:
                    # Recorrido de datos
                    for i, transaccion in enumerate(historial_transacciones, 1):
                        print(f"{i}. {transaccion}")
                print(f"Saldo final: ${saldo:.2f}")

            case "5":
                print("Gracias por usar el cajero. ¡Vuelva pronto!")
                continuar = False

            case _:
                print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    simulador_cajero()

# Se creo un simulador de cajero
