# ¿Cómo funcionan las asignaciones aumentadas?

La **asignación aumentada** combina una operación binaria con una asignación en un solo paso. Toma una variable, le aplica una operación con otro valor y almacena el resultado nuevamente en la misma variable.

Si estás familiarizado con un lenguaje como JavaScript, probablemente has oído hablar del operador de asignación de suma (`+=`) o de resta (`-=`), entre otros. Esos operadores también existen en Python; se conocen como operadores de asignación aumentada.

## Sintaxis

La sintaxis básica de una asignación aumentada es:

```python
variable <operator>= value
```

Es una forma más eficiente de escribir:

```python
variable = variable <operator> value
```

Por ejemplo, podemos usar la asignación aumentada para sumar `5` a una variable existente:

```python
my_var = 10
my_var += 5

print(my_var)  # 15
```

La misma operación, sin asignación aumentada, se escribe así:

```python
my_var = 10
my_var = my_var + 5

print(my_var)  # 15
```

La ventaja de la asignación aumentada es que ofrece una forma concisa y legible de actualizar el valor de una variable sin repetir su nombre. Esto reduce la redundancia y la posibilidad de errores tipográficos.

## Operadores de asignación aumentada

Cada operador aritmético puede usarse en una asignación aumentada.

### Resta (`-=`)

Resta el operando derecho del valor de la variable y almacena la diferencia en esa variable:

```python
count = 14
count -= 3

print(count)  # 11
```

### Multiplicación (`*=`)

Multiplica la variable por el operando derecho y almacena el producto en la variable:

```python
product = 65
product *= 7

print(product)  # 455
```

### División (`/=`)

Divide la variable por el operando derecho y almacena el resultado en la variable:

```python
price = 100
price /= 4

print(price)  # 25.0
```

### División de piso (`//=`)

Realiza una división de piso y almacena el resultado en la variable:

```python
total_pages = 23
total_pages //= 5

print(total_pages)  # 4
```

### Módulo (`%=`)

Calcula el resto de la división y lo almacena en la variable:

```python
bits = 35
bits %= 2

print(bits)  # 1
```

### Exponenciación (`**=`)

Eleva la variable a la potencia del operando derecho y almacena el resultado en la variable:

```python
power = 2
power **= 3

print(power)  # 8
```

## Asignaciones aumentadas con cadenas

Algunos operadores de asignación aumentada también funcionan con cadenas. El operador de suma concatena cadenas:

```python
greet = 'Hello'
greet += ' World'

print(greet)  # Hello World
```

El operador de multiplicación repite una cadena:

```python
greet = 'Hello'
greet *= 3

print(greet)  # HelloHelloHello
```

Otros operadores de asignación aumentada producen un `TypeError` al usarse con cadenas. Por ejemplo:

```python
greet = 'Hello'
greet -= ' World'

# TypeError: unsupported operand type(s) for -=: 'str' and 'str'
```

```python
greet = 'Hello'
greet /= 'World'

# TypeError: unsupported operand type(s) for /=: 'str' and 'str'
```

## Incremento y decremento en Python

Los operadores de incremento y decremento (`++` y `--`) no funcionan en Python como en otros lenguajes. Python evita deliberadamente estos atajos para mantener el código claro y explícito.

En lugar de `x++`, puedes escribir `x += 1` para incrementar el valor de `x` en uno.

Escribir `++x` en Python solo aplica el signo más unario dos veces; no incrementa el valor:

```python
my_var = 5

print(+my_var)   # 5
print(++my_var)  # 5
print(+++my_var) # 5

my_var += 1

print(my_var)  # 6
```
