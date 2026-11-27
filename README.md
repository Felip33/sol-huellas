# Huellas diarias del laboratorio SOL

Registro prospectivo **sin dinero** de 16 estrategias sobre SOL (Binance), desde el 2026-11-28 (UTC).
Cada día, antes de las 02:00 UTC, se anota qué posición tendría cada estrategia y se publica aquí una huella SHA-256 de esa anotación.

Por qué: una huella publicada el mismo día impide cambiar después lo anotado. Cuando se publique el registro completo, cualquiera
puede comprobar que coincide con estas huellas usando `verificar.py` (solo Python estándar):

    python verificar.py registro.jsonl huellas.txt

* `huellas.txt`: una línea por día, `AAAA-MM-DD hash`. Cada huella encadena con la del día anterior.
* `PREREGISTRO_REGISTRO_OLA3.md`: las reglas, fijadas antes del primer día, y cuándo y cómo se evalúa (una sola vez, el 2027-05-26).
* `PREREGISTRO_OLA3_VALIDACION.md`: cómo se validaron las estrategias antes del registro. Resultado: ninguna superó las pruebas contra el azar.

Esto es investigación, no una recomendación de inversión. No se opera con dinero.
