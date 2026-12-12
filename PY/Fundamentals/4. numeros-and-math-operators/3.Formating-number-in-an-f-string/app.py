"""Ejemplos de formato con f-strings."""

# Mostrar el nombre original incluyendo los espacios al inicio y al final.
messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")

# Formatear un número con exactamente dos decimales no cambia su valor.
value = 12.5
print(f"{value:.2f}")  # 12.50
print(value)  # 12.5

# El formato redondea únicamente la representación mostrada.
value = 12.3456
print(f"{value:.2f}")  # 12.35
print(value)  # 12.3456

# El resultado de un f-string es una cadena.
value = 12.3456
display = f"{value:.2f}"
print(display)  # 12.35
print(type(display))  # <class 'str'>
print(type(value))  # <class 'float'>

# round() devuelve un número; no garantiza mostrar ceros finales.
value = 12.5
rounded_value = round(value, 2)
formatted_value = f"{value:.2f}"
print(rounded_value)  # 12.5
print(formatted_value)  # 12.50

# El formato también ayuda a mostrar resultados de floats de forma legible.
total = 0.1 + 0.2
print(total)  # 0.30000000000000004
print(f"{total:.2f}")  # 0.30
