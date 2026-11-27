# Pre-registro: registro prospectivo de los 16 modelos en observación (2026-11-27), escrito antes del primer día

Aprobado por el propietario ("si porfa aprobado"). Solo simulación sobre datos que se publican cada día: sin dinero, claves, cuentas
ni órdenes. No sustituye al registro prospectivo de #1 y #52 que ya corre desde el 2026-11-27 (tarea `SOLLAB_Forward`): se añade.

## Qué se anota
* Modelos: #1, #3, #4, #5, #15, #17, #23, #33, #41, #42, #52, "#1 WF", "#52 WF", "#42 WF" y las dos combinaciones (16).
* Reglas y configuración exactamente las de la ola 3 (`docs/PREREGISTRO_OLA3_VALIDACION.md`): último precio, liquidación con mark,
  funding en el corte, deslizamiento según volatilidad, tamaño por volatilidad (20 % anual, máximo 2x) y límite de caída del 20 %.
* Parámetros congelados de las series WF, elegidos con todos los tramos hasta 2026-11-21: #1 ventana 30 y trailing 4 ATR;
  #52 umbral 1,5 y SMA 30; #42 umbral z 1,0 y ventana 60. Pesos de la combinación inversa a volatilidad: #1 WF 0,305;
  #52 WF 0,4445; #42 WF 0,2505. Ninguno se cambia después.
* Primer día: **2026-11-28 (UTC)**, con 1000 USD por modelo. Cada día, antes de las 02:00 UTC, se anota la posición en la apertura,
  el stop, el tamaño y el capital simulado. Si no se anota a tiempo, el día queda "perdido"; nunca se rellena hacia atrás.

## Datos en tiempo real
* Velas de Binance (último precio y mark), funding, cierres diarios de BTC y otras L1, volumen spot: API pública.
* Métricas de interés abierto y ratios: data.binance.vision (mismo origen que la historia); para las horas aún no publicadas allí,
  la API pública `futures/data` (la marca T se toma como el último valor de la hora anterior: aproximación declarada).
* **Foto diaria** de DeFiLlama, Alternative.me y FRED tal como se publican ese día, en `forward3/fotos/AAAA-MM-DD/` con su SHA-256.
  Así se puede medir después cuánto revisan sus datos hacia atrás (la #41 y la #42 dependen de esto). Si una fuente falla, se usa la
  foto anterior y se anota.

## Huella inalterable
* Registro de solo añadir (`forward3/registro.jsonl`), cada línea encadenada por SHA-256 con la anterior, con huellas de los datos
  de entrada y de las fotos, y el commit del código.
* Cada día se añade la huella a `forward3/huellas.txt`, lista para publicar. **No se publica nada fuera del equipo** (cadena de
  Solana u otro sitio) sin la aprobación expresa del propietario.

## Evaluación (única, a los 180 días: 2027-05-26, con al menos 90 % de días anotados)
Por modelo: retorno neto, caída máxima, operaciones, intervalo del 95 % del Sharpe por bootstrap de bloques (bloque medio 20 días) y
comparación con no operar y con comprar y mantener SOL. Se dice "sigue en observación" si el retorno es positivo, la caída no pasa del
20 % y el límite inferior del intervalo es mayor que 0; si no, "descartada". Con 180 días la potencia es baja: aprobar no demostrará
una ventaja, solo que no se ha caído. Ningún resultado parcial cambiará estas reglas.
