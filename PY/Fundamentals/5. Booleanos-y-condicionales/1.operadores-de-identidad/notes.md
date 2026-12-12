# Operadores de identidad en Python

En Python, las variables son nombres que se refieren a objetos. Los operadores de identidad comprueban si dos operandos se refieren al mismo objeto.

- `is` devuelve `True` si ambos operandos se refieren al mismo objeto; de lo contrario, devuelve `False`.
- `is not` devuelve el resultado opuesto.

## Identidad e igualdad

La identidad es diferente de la igualdad:

- `==` y `!=` comparan los valores.
- `is` y `is not` comparan si los operandos son el mismo objeto.

Usa operadores de igualdad para comparar valores numéricos o cadenas. Por ejemplo, dos listas diferentes pueden tener los mismos valores y ser iguales (`==`), pero no ser el mismo objeto (`is`):

```python
first_list = [1, 2, 3]
second_list = [1, 2, 3]
same_list = first_list

print(first_list == second_list)  # True: mismos valores
print(first_list is second_list)  # False: objetos distintos
print(first_list is same_list)  # True: mismo objeto
```

## `None` y los valores singleton

`None` representa la ausencia de un valor y es el único valor del tipo `NoneType`. `None`, `True` y `False` son singletons: existe exactamente un objeto para cada uno de esos valores.

### Comprobar `None`

Puedes usar `is None` para comprobar si falta un valor, o `is not None` para comprobar si está presente:

```python
response = None

print(response is None)  # True
print(response is not None)  # False
```

`None` es falsy, pero no es el mismo objeto que `False`. Por ejemplo, una respuesta puede ser `True` para indicar que sí, `False` para indicar que no, o `None` si todavía no se ha respondido:

```python
response = False

if response is None:
    print('No answer yet')
else:
    print('An answer was given')  # An answer was given
```

Usar `if not response` en este caso trataría `False` y `None` por igual. La comprobación de identidad permite distinguir una respuesta negativa de una respuesta ausente.

### Comprobar `True` y `False`

También puedes usar identidad para comprobar específicamente los objetos booleanos:

```python
response = False

print(response is True)  # False
print(response is False)  # True
print(response is not None)  # True
```

Estas comprobaciones preguntan si `response` es exactamente `True`, exactamente `False` o un objeto distinto de `None`. No se limitan a comprobar la veracidad del valor.

Para banderas booleanas ordinarias, usa pruebas directas de verdad, como `if is_ready` o `if not is_ready`. Usa `is True` o `is False` cuando necesites distinguir específicamente un objeto booleano de otros valores posibles, como en una respuesta que también puede ser `None`.
