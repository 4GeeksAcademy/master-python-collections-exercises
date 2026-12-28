# `009` Las filas copiadas

Este programa crea una cuadrícula de ceros y escribe un `1` en la primera fila. Pero el `1` aparece en **todas** las filas.

`[[0] * 3] * 2` crea una fila y la repite. La cuadrícula no tiene dos filas: tiene **la misma fila dos veces**. Es el mismo problema que en el carrito compartido.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira la cuadrícula.

2. Corrige `create_grid(rows, columns)` para que cada fila sea una lista distinta.

## 📎 Resultado esperado:

```text
[1, 0, 0]
[0, 0, 0]
```

## 💡 Pistas:

+ Crea una fila nueva **dentro** del bucle y añádela a la cuadrícula con `append`.

+ `[0] * columns` está bien para una fila, porque los números no se pueden cambiar por dentro.
