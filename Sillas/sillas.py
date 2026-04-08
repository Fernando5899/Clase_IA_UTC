def calcular_acomodos(cantidad_personas):
    # Empezamos el contador en 1 (si empezamos en 0, toda la multiplicación dará 0)
    total_combinaciones = 1

    # Hacemos un ciclo que vaya multiplicando los números: 1 * 2 * 3 * 4...
    for i in range(1, cantidad_personas + 1):
        total_combinaciones = total_combinaciones * i

    return total_combinaciones


# Calculamos para 4 personas en 4 sillas
resultado_4 = calcular_acomodos(4)
print("Formas de acomodar a 4 personas:", resultado_4)

# Calculamos para 50 personas en 50 sillas
resultado_50 = calcular_acomodos(50)
print("\nFormas de acomodar a 50 personas:")
print(resultado_50)