# `015` Contador de letras

Contar es uno de los usos más comunes de un diccionario: la clave es lo que cuentas y el valor es cuántas veces aparece.

## 📝 Instrucciones:

1. Completa `count_letters(text)`. Retorna un diccionario con cada letra y el número de veces que aparece.

2. Mayúsculas y minúsculas son la misma letra: cuéntalas todas como minúsculas.

3. No cuentes los espacios.

## 📎 Ejemplo:

```py
print(count_letters("Hello World"))
# {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
```

## 💡 Pistas:

+ `"Hello".lower()` te da `"hello"`.

+ Puedes recorrer un texto con un `for`, letra por letra.

+ La primera vez que ves una letra, todavía no está en el diccionario: empiézala en `1`. Las siguientes veces, suma `1`.
