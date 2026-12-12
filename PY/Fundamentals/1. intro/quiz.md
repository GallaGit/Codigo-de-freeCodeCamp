# Quiz — Fundamentos básicos de Python

Para aprobar el quiz, debes responder correctamente al menos **18 de las 20** preguntas a continuación.

Marca tu respuesta cambiando `[ ]` por `[x]`.

---

## 1.

¿Cuál de las siguientes funciones se utiliza para verificar si una variable coincide con un tipo de dato específico?

- [ ] `istype()`
- [ ] `isvariable()`
- [ ] `isdata()`
- [x] `isinstance()`

---

## 2.

¿Cuál de las siguientes NO es una forma de concatenación de cadenas?

- [ ] ```python
  developer = 'Jessica'
  greeting = 'My name is ' + developer + '.'
  ```
- [ ] ```python
  developer = 'Jessica'
  age = 30
  greeting = 'My name is ' + developer + ' and I am ' + str(age) + ' years old.'
  ```
- [x] ```python
  developer = 'Jessica'
  greeting = x'My name is {developer}.'
  ```
- [ ] ```python
  greeting = 'My name is '
  developer = 'Jessica'
  greeting += developer
  ```

---

## 3.

¿Cuál de las siguientes funciones devuelve el número de caracteres en una cadena?

- [ ] `length()`
- [ ] `counting()`
- [ ] `iscount()`
- [x] `len()`

---

## 4.

¿Qué será `result` en este ejemplo?

```python
developer = 'Naomi'

result = developer.endswith('N')  # ?
```

- [ ] `None`
- [ ] `True`
- [x] `False`
- [ ] `Undefined`

---

## 5.

¿Qué ocurre cuando sumas un flotante y un entero?

- [ ] El resultado será un entero.
- [ ] El resultado será un mensaje de error.
- [x] El resultado será un flotante.
- [ ] El resultado será `None`.

---

## 6.

¿Cuál de las siguientes es la forma correcta de definir una función?

- [ ] ```python
  def get_sum(num_1, num_2)
      return num_1 + num_2
  ```
- [ ] ```python
  set get_sum(num_1, num_2):
      return num_1 + num_2
  ```
- [ ] ```python
  def get_sum[num_1, num_2]:
      return num_1 + num_2
  ```
- [x] ```python
  def get_sum(num_1, num_2):
      return num_1 + num_2
  ```

---

## 7.

¿Qué se imprimirá en el terminal?

```python
def greet():
    pass

print(greet())  # ?
```

- [ ] `TypeError`
- [x] `None`
- [ ] `Null`
- [ ] `RangeError`

---

## 8.

¿Cuál de las siguientes afirmaciones es falsa al nombrar variables?

- [ ] Los nombres de las variables no pueden ser una de las palabras reservadas de Python como `if`, `class`, o `def`.
- [ ] Los nombres de variables pueden contener letras (`a-z`, `A-Z`), dígitos (`0-9`) y guiones bajos (`_`).
- [x] Los nombres de variables no deben tener más de 10 caracteres; de lo contrario, Python generará un error.
- [ ] Los nombres de variables solo pueden comenzar con una letra o un guion bajo (`_`), no con un número.

---

## 9.

¿Cuál de los siguientes NO es un tipo de dato integrado en Python?

- [x] `Generic`
- [ ] `NoneType`
- [ ] `int`
- [ ] `float`

---

## 10.

¿Cuál de los siguientes devolverá una nueva cadena con todos los caracteres convertidos a mayúsculas?

```python
developer = 'Jessica'
```

- [ ] `developer.toUpper()`
- [ ] `developer.up()`
- [x] `developer.upper()`
- [ ] `developer.isupper()`

---

## 11.

¿Cuál de las siguientes funciones se utiliza para obtener la entrada de un usuario?

- [ ] `read()`
- [x] `input()`
- [ ] `cout()`
- [ ] `prompt()`

---

## 12.

¿Cuál será el resultado del siguiente código?

```python
message = 'Python is fun!'

print(message[0:6])  # ?
```

- [ ] `is`
- [ ] `Py`
- [x] `Python`
- [ ] `fun`

---

## 13.

¿Qué hace el método `split()`?

- [ ] Este método elimina los espacios en blanco al principio y al final de una cadena.
- [x] Este método se utiliza para dividir una cadena en una lista de subcadenas.
- [ ] Este método reemplaza parte de una cadena con otra cadena.
- [ ] Este método une una colección de cadenas con un separador.

---

## 14.

¿Qué imprimirá lo siguiente en el terminal?

```python
example_list = ['example', 'dashed', 'name']

joined_str = ' '.join(example_list)
print(joined_str)  # ?
```

- [ ] `TypeError`
- [x] `example dashed name`
- [ ] `dashed name`
- [ ] `None`

---

## 15.

¿Cuál de los siguientes métodos crea una tabla de mapeos uno a uno de caracteres para la traducción?

- [ ] `str.translations()`
- [ ] `str.tran()`
- [ ] `str.gettranslate()`
- [x] `str.maketrans()`

---

## 16.

¿Cuál será el resultado del siguiente código?

```python
int_1 = 4
int_2 = 2

print(int_1 ** int_2)  # ?
```

- [x] `16`
- [ ] `2`
- [ ] `8`
- [ ] `4`

---

## 17.

¿Qué devolverá el método `find()` si no se encuentra ninguna aparición de la subcadena en una cadena?

- [ ] `1`
- [ ] `0`
- [ ] `-2`
- [x] `-1`

---

## 18.

¿Cuál de los siguientes métodos cuenta cuántas veces aparece una subcadena en una cadena?

- [ ] `counting()`
- [ ] `counter()`
- [ ] `hascount()`
- [x] `count()`

---

## 19.

¿Qué hace la división entera en Python?

- [ ] Este operador se utiliza para elevar un número a la potencia de otro.
- [ ] Este operador se utiliza para multiplicar dos números y redondear el resultado al número entero más cercano.
- [x] Este operador se utiliza para dividir dos números y redondear hacia abajo al número entero más cercano.
- [ ] Este operador se utiliza para convertir un flotante a un entero.

---

## 20.

¿Cuál de las siguientes funciones se utiliza para redondear un número al entero más cercano?

- [x] `round()`
- [ ] `ceil()`
- [ ] `float()`
- [ ] `floor()`
