# Operadores de identidad: is e is not

# `is` y `is not` comparan identidad, no igualdad de valores.
first_list = [1, 2, 3]
second_list = [1, 2, 3]
same_list = first_list

print(first_list == second_list)  # True: tienen los mismos valores
print(first_list is second_list)  # False: son objetos distintos
print(first_list is same_list)  # True: se refieren al mismo objeto

# None es un singleton; comprueba su identidad con `is None`.
response = None

print(response is None)  # True
print(response is not None)  # False

# None es distinto de False, aunque ambos son falsy.
response = False

if response is None:
    print('No answer yet')
else:
    print('An answer was given')  # An answer was given

# Comprobaciones de identidad para los valores booleanos singleton.
response = False

print(response is True)  # False
print(response is False)  # True
print(response is not None)  # True

# Para comprobar la veracidad habitual, usa `if` o `if not`.
is_ready = True

if is_ready:
    print('Ready')

if not is_ready:
    print('Not ready')
