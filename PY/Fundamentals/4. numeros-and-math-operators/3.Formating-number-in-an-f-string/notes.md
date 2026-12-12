# Formatear números en un f-string

A veces un número es correcto para los cálculos, pero al imprimirlo puede parecer incompleto. Por ejemplo, al mostrar un precio, `12.50` puede resultar más natural que `12.5`.

Un f-string permite controlar cómo se muestra un número sin cambiar el valor original. Así puedes seguir usando ese valor en otros cálculos.

## Cómo funcionan las especificaciones de formato

La expresión `f"{value:.2f}"` muestra `value` con exactamente dos dígitos después del punto decimal. Dentro de las llaves:

- `:` inicia la especificación de formato.
- `.2` indica dos posiciones decimales.
- `f` solicita una representación de punto fijo, en notación decimal.

```python
value = 12.5

print(f"{value:.2f}")  # 12.50
print(value)  # 12.5
```

El formato agrega un cero final para completar las dos posiciones, pero el valor guardado en `value` sigue siendo `12.5`. Si el valor tiene más decimales, se redondea solo para mostrarlo:

```python
value = 12.3456

print(f"{value:.2f}")  # 12.35
print(value)  # 12.3456
```

## El resultado del f-string es una cadena

Un f-string produce un valor de tipo `str`. Puedes guardar esa representación por separado y seguir usando el número original en operaciones:

```python
value = 12.3456
display = f"{value:.2f}"

print(display)  # 12.35
print(value)  # 12.3456
print(type(display))  # <class 'str'>
print(type(value))  # <class 'float'>
```

## Diferencia entre `round()` y el formato de f-string

`round(value, 2)` devuelve un número que puedes usar en cálculos. Al imprimirlo, Python no garantiza que aparezcan ceros finales. El formato `.2f`, en cambio, siempre muestra dos decimales:

```python
value = 12.5

rounded_value = round(value, 2)
formatted_value = f"{value:.2f}"

print(rounded_value)  # 12.5
print(formatted_value)  # 12.50
```

## El formato no cambia el valor subyacente

Algunos números decimales, como `0.1` y `0.2`, solo pueden aproximarse cuando se almacenan como `float`. Por eso su suma puede verse inesperada al imprimirla directamente:

```python
total = 0.1 + 0.2

print(total)  # 0.30000000000000004
print(f"{total:.2f}")  # 0.30
```

El f-string redondea la representación para mostrarla; el valor de `total` no cambia.

## Ejercicio anterior: mostrar un nombre con sus espacios

Para que los espacios iniciales y finales sean visibles, imprime el nombre entre comillas simples:

```python
messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")
```

Salida:

```text
Original name: '  sARaH dAVis  '
```
