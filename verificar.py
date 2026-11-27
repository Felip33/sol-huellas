"""Verifica un registro diario contra las huellas publicadas. Solo usa la biblioteca estándar de Python.

    python verificar.py registro.jsonl huellas.txt

Cada línea del registro lleva `prev_hash` y `hash`. hash = SHA-256(prev_hash + JSON de la línea sin esos dos campos,
con claves ordenadas). La primera línea parte de 64 ceros. Cada huella publicada es "AAAA-MM-DD hash".
"""

import hashlib
import json
import sys


def main(reg: str, hue: str) -> int:
    prev, ok, by_day = "0" * 64, True, {}
    for n, line in enumerate(open(reg, encoding="utf-8"), 1):
        if not line.strip():
            continue
        r = json.loads(line)
        body = {k: v for k, v in r.items() if k not in ("hash", "prev_hash")}
        h = hashlib.sha256((prev + json.dumps(body, sort_keys=True)).encode()).hexdigest()
        if r["prev_hash"] != prev or r["hash"] != h:
            print(f"línea {n} ({r.get('day')}): la cadena está rota")
            ok = False
        by_day[r["day"]] = r["hash"]
        prev = r["hash"]
    for line in open(hue, encoding="utf-8"):
        if line.strip():
            day, h = line.split()
            if by_day.get(day) != h:
                print(f"{day}: la huella publicada no coincide con el registro")
                ok = False
    print("todo coincide" if ok else "hay diferencias")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
