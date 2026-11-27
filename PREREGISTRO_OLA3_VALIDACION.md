# Pre-registro ola 3: validación honesta (2026-11-26), escrito y guardado antes de correr

Aprobado por el propietario: "lo apruebo siempre y cuando seamos más rigurosos". Se mantienen todas las pruebas anteriores
(incluida "Gana al azar") y se añaden pruebas más estrictas. No se quita ninguna función: el motor conserva su comportamiento por
defecto y los resultados de las olas 1 y 2 quedan como están. Solo simulación; sin dinero, claves ni cuentas.
El implementador y el auditor son la misma instancia (Claude): no hay revisión independiente.

## Lo que ya se sabe (declarado antes de correr)
* Todo el historial hasta 2026-11-21 ya fue mirado en las olas 1 y 2. **Ningún tramo histórico es un examen limpio.**
  El periodo final 2025-06-01 a 2026-11-21 se llama "reservado pero contaminado". La única prueba limpia es el registro prospectivo
  (desde 2026-11-27), que esta ola no toca.
* Los parámetros vienen de un informe escrito con conocimiento del pasado. El walk-forward de las estrategias de parámetros fijos
  solo mide estabilidad en el tiempo, no capacidad de predecir.
* Expectativa: lo más probable es que ninguna estrategia llegue a "candidata".

## Configuración de simulación v3 (la que decide)
* Ejecución, señales y stops con el **último precio negociado** (velas 1 h agregadas desde 1 m) en todas las estrategias horarias o
  más lentas, incluidas las de la ola 1 (que antes usaban mark). Las de 1 m y 15 m siguen con sus velas.
* Liquidación disparada con velas **mark** de 1 h (como Binance) en las estrategias horarias o más lentas.
* Funding: lo paga quien tiene la posición abierta justo antes del corte.
* Comisión 0,05 % por lado. Deslizamiento por vela = máx(0,05 %; 0,1 x ATR14 de 1 h / precio), con el ATR de la hora anterior; el
  doble en salidas por stop.
* Las de dos patas (56, 59, 60) siguen con su motor (sin liquidación ni deslizamiento variable): se declara como limitación.

## Riesgo (se aplica en la versión que decide)
* Tamaño por volatilidad: tamaño = tamaño propio x mín(0,20 / σ, 2), con σ = volatilidad anualizada de 30 días de SOL conocida al
  decidir. Apalancamiento máximo 2x.
* Límite de caída del 20 % (200 USD sobre 1000) dentro de cada tramo: si el capital toca el 80 % de su máximo, se cierra y no se
  opera hasta el siguiente tramo. Tocar el límite cuenta como fallo de riesgo.
* La caída máxima se mide con el peor precio de cada vela y se reporta en cada tramo.
* Las de dos patas no llevan este control (su motor no lo tiene); se reportan igual.
* También se informa la versión sin control de riesgo (1x, tamaño propio).

## Tramos
* Walk-forward, 6 tramos de prueba: 2022-07-01 a 2022-12-31, 2023-01-01 a 06-30, 2023-07-01 a 12-31, 2024-01-01 a 06-30,
  2024-07-01 a 12-31, 2025-01-01 a 05-31. Entrenamiento = todo lo anterior al tramo (ventana creciente; el primer entrenamiento tiene unos 21 meses, desde 2020-09).
* Periodo final: 2025-06-01 a 2026-11-21.
* Cada tramo empieza con 1000 USD y sin posición; las señales usan el historial previo para calentarse.

## Ensayos de esta ola
* Las 43 estrategias de las olas 1 y 2 con la configuración v3.
* Profundización con selección de parámetros solo en entrenamiento (el de mayor Sharpe diario en el entrenamiento, con la
  configuración v3 y el control de riesgo; en empate, el primero de la lista):
  * #1: ventana {14, 21, 30, 42} x trailing ATR {2, 3, 4} = 12 variantes.
  * #52: umbral {1,2; 1,5; 1,8} x SMA {15, 20, 30} = 9 (EGARCH con ventana de 365 días, un hilo).
  * #42: umbral de entrada z {1,0; 1,5; 2,0} x ventana del z {30, 60, 90} días = 9.
  * Resultado: tres series "#1 WF", "#52 WF", "#42 WF".
* Combinaciones de las tres series WF: (a) capital igual en tres subcuentas sin rebalanceo dentro del tramo; (b) pesos inversos a la
  volatilidad de cada serie en el entrenamiento, fijados al empezar cada tramo, sin rebalanceo dentro del tramo.
* Total de modelos juzgados: 43 + 3 + 2 = 48.
* Número de ensayos para el Deflated Sharpe: N = 159 (43 de las olas 1-2, 2 selectores, 36 variantes de sensibilidad, 30 variantes
  de rejilla, 43 re-corridas v3, 5 series nuevas).

## Pruebas (sobre los retornos diarios fuera de muestra: tramos WF + periodo final, 2022-07-01 a 2026-11-21)
1. **Bootstrap estacionario por bloques** (bloque medio de 20 días, 5000 réplicas, semilla 20261126): intervalo de confianza del 95 %
   del Sharpe anual.
2. **StepM de Romano y Wolf** (equivalente por pasos del reality check de White) contra no operar, con los 48 modelos, α = 0,05,
   bloque medio de 20 días, 5000 réplicas. Se informa también el p-valor del SPA de Hansen para la familia.
3. **Deflated Sharpe** con N = 159 y la varianza de los Sharpe de los 48 modelos fuera de muestra.
4. **Placebo de desplazamiento ("Gana al azar" estricto):** las señales de cada estrategia se desplazan en bloque un número de días al
   azar (entre 30 días y la longitud menos 30, circular), conservando su estructura pero rompiendo su relación con los precios.
   500 réplicas, el mismo desplazamiento para todas en cada réplica. Supera la prueba si su Sharpe real está por encima del p95 del
   **máximo** de los Sharpe desplazados de todas las estrategias (control del error de familia). Se excluyen por coste las de 1 m
   (#31, #38): no pueden ser candidatas. Las WF y combinaciones usan los parámetros elegidos en cada tramo.
5. **"Gana al azar" original** (carteras al azar con mismo número, dirección, duración y tamaño) sobre el periodo fuera de muestra,
   y **"No es suerte" original**: se siguen informando.

## Veredicto (fijado ahora, con la versión con control de riesgo)
* **Descartada** si el retorno del walk-forward es <= 0, o el del periodo final es <= 0, o tiene menos de 10 operaciones fuera de muestra.
* **Candidata** si no está descartada y cumple TODO: StepM significativa; límite inferior del IC 95 % del Sharpe > 0;
  Deflated Sharpe > 0,95; supera el placebo de desplazamiento; al menos 30 operaciones fuera de muestra; positiva en al menos 4 de los
  6 tramos WF; nunca toca el límite de caída del 20 % en ningún tramo.
* **En observación**: el resto. Se dice qué criterio falla.
* Comprar y mantener SOL se informa en los mismos tramos, como referencia (no es criterio).

## Qué no se hace
No se cambian reglas, rejillas, tramos ni umbrales después de ver resultados. Si hay que corregir un error, será una corrección fechada
que dice qué cambió y por qué, y se conservan los resultados anteriores.

## Aclaración 1 (2026-11-26, al programar y antes de correr nada)
Detalles que el texto anterior no fijaba. Ninguno se decidió viendo resultados.
* Todo el historial se parte en tramos de unos 6 meses: S0 (2020-09-15 a 12-31), S1 (2021 1.er semestre), S2 (2021 2.º), S3 (2022 1.er)
  y luego los 6 tramos WF y el periodo final. El "entrenamiento" de un tramo es la unión de todos los tramos anteriores, cada uno
  simulado con 1000 USD y el control de riesgo. Así el límite de caída se aplica igual en entrenamiento y en prueba.
* La rejilla de la #42 cambia el umbral de la entrada **larga** y la ventana del z; la entrada corta conserva su regla
  (z < -1 tras haber pasado de 2). Con (1,5; 60) es idéntica a la original (hay una prueba que lo comprueba).
* La caída de las combinaciones se mide con cierres diarios de la cartera; cada subcuenta tiene su propio límite de caída.
* El placebo repite también la selección de parámetros de #1, #52 y #42 sobre las señales desplazadas.
* "Gana al azar" original: una corrida continua de 2022-07-01 a 2026-11-21 con el tamaño por volatilidad y sin el límite de caída
  (la prueba original no lo tenía).
* La #52 se reconstruye con la misma función que usaron las pruebas de resistencia (EGARCH de 365 días, un hilo).
