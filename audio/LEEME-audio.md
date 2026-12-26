# Audio del sitio

**Voz actual (desde 2026-12-15): Amazon Polly, voz Kazuha (japonés, motor neural).**
Antes se usaba VOICEVOX:No.7; se cambió para tener condiciones de uso claras para un sitio educativo público.
Según las preguntas frecuentes de Amazon Polly, el audio generado se puede guardar y reutilizar sin restricciones
de almacenamiento (siempre sujeto a los Términos de servicio de AWS).

## Cómo se hizo
- Las páginas de `tools/polly/` se abren en el navegador, piden las claves de AWS (no se guardan) y generan el audio con la API de Polly.
  - `1-frases.html`: las 180 frases de A1. Para cada frase hay tres opciones: **A** = acento indicado en kana de pronunciación
    (`x-amazon-pron-kana`, con el acento de `acentos.tsv`), **A。** = A con «。» al final, **B** = solo texto (acento automático de Polly).
    El autor escuchó y eligió la que coincide con el acento objetivo. Resultado: `seleccion-frases.json` (A: 121, B: 57, ×: 1 → se resolvió en `2-resto.html`).
  - `2-resto.html`: A1-7-016, unidad 2 (E2-001…004), frases sueltas (`audio/extra/`) y los 107 kana (`audio/kana/`).
    Para los kana: **K** = katakana en `pron-kana`, **H** = hiragana tal cual.
- `3-tei-te.html` (2026-12-17): las 9 frases de ている y て (A1-8-*, A1-9-*). El autor eligió A en las 9 (`seleccion-tei-te.json`).
- `5-mod2.html` (2026-12-18): las 10 frases de la unidad 13 (A1-10-011…016, 022, 024…026). Sustituye a `4-mod.html` (2026-12-17), cuyos audios A1-10-001…006 ya no se usan.
- `8-genki.html` (2026-12-26): frases con 元気. El autor regeneró dos (元気だよ y 元気じゃない) con la opción 4 (元気 y el resto en etiquetas `phoneme` separadas) y dejó las otras seis como estaban.
- `9-como-se-lee.html` (2026-12-26): 16 palabras y frases de `como-se-lee.html` (`audio/extra/`). El autor eligió la opción 1 (solo texto) en las 16.
- Los ZIP generados por las páginas se copiaron a `audio/` con los mismos nombres de archivo.

## Importante
- `tools/generar_audio*.py` y `audio/acentos.tsv`, `audio/correcciones.json` son del flujo anterior (VOICEVOX). El audio actual no depende de ellos.
- Si se añaden frases nuevas, hay que generarlas con las páginas de `tools/polly/` (o el mismo método) para que la voz sea la misma.
- Crédito en el pie de las páginas: «Voz sintética: Amazon Polly (Kazuha)».
