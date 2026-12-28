# `010` Dividir la cuenta

Una función puede retornar dos valores a la vez. Python los guarda en una **tupla**, que es como una lista que no puede cambiar:

```py
def first_and_last(items):
    return items[0], items[-1]


first, last = first_and_last(["a", "b", "c"])
```

La última línea **desempaqueta** la tupla: `first` es `'a'` y `last` es `'c'`.

## 📝 Instrucciones:

Unos amigos dividen la cuenta en monedas enteras. Las monedas que no se pueden repartir se dejan de propina.

1. Completa `split_bill(coins, people)`. Retorna dos valores: cuánto paga cada persona y cuántas monedas sobran.

2. Al final del programa, desempaqueta el resultado en dos variables, `each` y `left`, e imprímelas con el texto del ejemplo.

## 📎 Resultado esperado:

Con 50 monedas y 3 personas:

```text
Each pays 16, and 2 are left
```

## 💡 Pista:

+ `//` divide sin decimales y `%` te da el resto.
