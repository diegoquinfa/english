# Revisión docente por subagente

El QA automático (`tools/qa.py`) mide longitud, vocabulario, práctica y patrones.
No puede juzgar si la explicación enseña. Eso lo hace un revisor distinto del
autor, leyendo la clase completa.

## Qué recibe el revisor

- Todas las carpetas de un curso (o de un lote), con sus cinco archivos.
- `tools/PEDAGOGY.md` (criterios y umbrales).
- `tools/CONTENT-SPEC.md` (qué debe contener).
- La salida de `python3 tools/qa.py --level <nivel> --errors`.

## Qué produce

Un archivo `qa/<nivel>-<curso>.md` con:

```md
# Revisión pedagógica — <curso>

## Resumen
| Clase | Veredicto | Problema principal | Acción |
|---|---|---|---|
| 01-slug | ok / ajustar / dividir / fusionar | … | … |

## Detalle

### 01-slug — ajustar
- **Objetivo único:** sí / no (cuáles)
- **Teoría suficiente:** sí / no (qué falta)
- **Práctica suficiente:** sí / no (qué falta)
- **Carga cognitiva:** …
- **Ejemplos:** …
- **Errores que anticipa:** …
- **Cambios concretos:**
  1. …
  2. …
```

Y aplica los cambios si el brief lo autoriza (corregir en el sitio), o solo
reporta si el brief es de solo lectura.

## Preguntas de la revisión

1. ¿Cuál es el único objetivo? ¿Se cumple al terminar?
2. ¿El diagnóstico predice el error real de un hispanohablante?
3. ¿La explicación avanza en pasos pequeños o salta?
4. ¿Los ejemplos son naturales y variados?
5. ¿La práctica exige recuperar o solo reconocer?
6. ¿La autoevaluación mide el objetivo o cosas laterales?
7. ¿Hay teoría suficiente para practicar sin adivinar?
8. ¿Hay práctica suficiente para fijar la teoría?
9. ¿Qué sobra? ¿Qué falta?
10. ¿Se entiende sin tutor?

## Reglas de la revisión

- Un veredicto por clase, no una opinión general del curso.
- `dividir` exige proponer el corte exacto (qué queda en cada clase).
- `fusionar` exige nombrar la clase destino.
- No reescribas por gusto: solo lo que afecta al aprendizaje.
- No toques `notes.md` ni los índices.
- Si una corrección cambia el objetivo de la clase, avísalo como decisión de producto.
