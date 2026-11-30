# ¿Cómo trabajar con enteros y números de punto flotante?

Los enteros y los números de punto flotante (`float`) son los principales tipos de datos numéricos en Python. Con ellos puedes almacenar datos numéricos y realizar operaciones matemáticas.

En esta guía veremos qué son los enteros y los `float`, cómo hacer operaciones aritméticas con ellos y algunas funciones útiles de Python.

## Enteros

Los enteros son números sin parte decimal, ya sean positivos o negativos:

```python
my_int_1 = 56
my_int_2 = -4

print(type(my_int_1))  # <class 'int'>
print(type(my_int_2))  # <class 'int'>
```

### Suma

```python
my_int_1 = 56
my_int_2 = 12

sum_ints = my_int_1 + my_int_2
print('Integer Addition:', sum_ints)  # Integer Addition: 68
```

### Resta

```python
my_int_1 = 56
my_int_2 = 12

diff_ints = my_int_1 - my_int_2
print('Integer Subtraction:', diff_ints)  # Integer Subtraction: 44
```

### Multiplicación

```python
my_int_1 = 12
my_int_2 = 4

product_ints = my_int_1 * my_int_2
print('Integer Multiplication:', product_ints)  # Integer Multiplication: 48
```

### División

El operador `/` devuelve un número de punto flotante, incluso cuando ambos operandos son enteros:

```python
my_int_1 = 56
my_int_2 = 12

div_ints = my_int_1 / my_int_2
print('Division:', div_ints)  # Division: 4.666666666666667
```

## Números de punto flotante

Los números de punto flotante son números positivos o negativos con decimales, como `3.14`, `-0.5` o `0.0`:

```python
my_float_1 = -12.0
my_float_2 = 4.9

print(type(my_float_1))  # <class 'float'>
print(type(my_float_2))  # <class 'float'>
```

### Suma

```python
my_float_1 = 5.4
my_float_2 = 12.0

float_addition = my_float_1 + my_float_2
print('Float Addition:', float_addition)  # Float Addition: 17.4
```

### Resta

```python
my_float_1 = 5.4
my_float_2 = 12.0

float_subtraction = my_float_2 - my_float_1
print('Float Subtraction:', float_subtraction)  # Float Subtraction: 6.6
```

### Multiplicación

```python
my_float_1 = 5.4
my_float_2 = 12.0

float_multiplication = my_float_2 * my_float_1
print('Float Multiplication:', float_multiplication)  # Float Multiplication: 64.80000000000001
```

### División

```python
my_float_1 = 5.4
my_float_2 = 12.0

float_division = my_float_2 / my_float_1
print('Float Division:', float_division)  # Float Division: 2.222222222222222
```

## Operaciones con enteros y `float`

Si sumas un entero y un `float`, el resultado se convierte automáticamente en un `float`. Lo mismo ocurre con otras operaciones aritméticas básicas que mezclan enteros y `float`.

```python
my_int = 56
my_float = 5.4

sum_int_and_float = my_int + my_float

print(sum_int_and_float)  # 61.4
print(type(sum_int_and_float))  # <class 'float'>
```

### Módulo

El operador de módulo (`%`) devuelve el resto de dividir el valor de la izquierda entre el de la derecha:

```python
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

mod_ints = my_int_1 % my_int_2
mod_floats = my_float_2 % my_float_1

print('Integer Modulo:', mod_ints)  # Integer Modulo: 8
print('Float Modulo:', mod_floats)  # Float Modulo: 1.1999999999999993
```

### División de piso

La división de piso (`//`) divide dos números y devuelve el resultado redondeado hacia abajo al entero más cercano. Si se usa con `float`, el resultado también será un `float`:

```python
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

floor_div_ints = my_int_1 // my_int_2
floor_div_floats = my_float_2 // my_float_1

print('Integer Floor Division:', floor_div_ints)  # Integer Floor Division: 4
print('Float Floor Division:', floor_div_floats)  # Float Floor Division: 2.0
```

### Exponenciación

El operador de exponenciación (`**`) eleva un número a la potencia de otro:

```python
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

exp_ints = my_int_1 ** my_int_2
exp_floats = my_float_1 ** my_float_2

print('Integer Exponentiation:', exp_ints)  # Integer Exponentiation: 951166013805414055936
print('Float Exponentiation:', exp_floats)  # Float Exponentiation: 614787626.1765089
```

## Precisión de los `float`

A veces, el resultado de una operación con `float` tiene más dígitos decimales de lo esperado. Por ejemplo, `0.1 + 0.2` da `0.30000000000000004` en lugar de `0.3`.

Esto sucede porque los números se almacenan en formato binario y algunas fracciones no pueden representarse exactamente en ese formato. Se guardan como aproximaciones finitas, de manera parecida a cómo `1/3` no puede representarse con un número finito de dígitos decimales (`0.33333...`). Esto produce pequeños errores de redondeo.

## Convertir entre tipos numéricos y cadenas

Python ofrece funciones integradas para convertir datos numéricos o cadenas en enteros y `float`.

### Convertir un entero a `float`

La función `float()` construye un número de punto flotante a partir del valor dado:

```python
my_int_1 = 56
my_float_1 = float(my_int_1)

print(my_float_1)  # 56.0
print(type(my_float_1))  # <class 'float'>
```

### Convertir un `float` a entero

La función `int()` construye un entero a partir del valor dado. Al convertir un `float`, descarta su parte decimal:

```python
my_float = 12.92563
my_int = int(my_float)

print(my_int)  # 12
print(type(my_int))  # <class 'int'>
```

### Convertir cadenas a números

También puedes usar `int()` y `float()` para convertir cadenas que contienen números:

```python
my_str_int = '45'
my_str_float = '7.8'

converted_int = int(my_str_int)
converted_float = float(my_str_float)

print(converted_int, type(converted_int))  # 45 <class 'int'>
print(converted_float, type(converted_float))  # 7.8 <class 'float'>
```

## Otras funciones numéricas

### `round()`

Redondea un número a la cantidad indicada de posiciones decimales. Si no se especifican posiciones, redondea al entero más cercano:

```python
my_num_1 = 4.798
my_num_2 = 4.253

rounded_num_1 = round(my_num_1)
rounded_num_2 = round(my_num_2, 1)

print(rounded_num_1)  # 5
print(rounded_num_2)  # 4.3
```

### `abs()`

Devuelve el valor absoluto de un número:

```python
num = -15

absolute_value = abs(num)
print(absolute_value)  # 15
```

### `pow()`

Eleva un número a la potencia de otro. Con un tercer argumento, también calcula la exponenciación modular:

```python
result_1 = pow(2, 3)  # Equivale a 2 ** 3
print(result_1)  # 8

result_2 = pow(2, 3, 5)  # Equivale a (2 ** 3) % 5
print(result_2)  # 3
```
