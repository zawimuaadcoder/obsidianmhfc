Eres mi asistente de producción. Vas a reunir las imágenes y los datos para una secuencia de 7 stories de Instagram que le regalo como muestra a una creadora, Patricia Belex (@patriciabelex), que vende formaciones de belleza. No publiques, no sigas, no des like, no comentes ni escribas a nadie. Solo mira, descarga y apunta.

## 0. Carpeta y nombres
- Crea en Descargas la carpeta `patricia_stories`.
- Guarda cada archivo con el nombre exacto que te indico (S1.jpg, S2.jpg…). Si una imagen está editada con IA, añade `_IA` al nombre (por ejemplo, `S3_IA.jpg`).
- Todas las imágenes finales en vertical 9:16 (1080×1920 o más). Si la original no es vertical, recórtala a 9:16 respetando las reglas de composición del punto 2.

## 1. Datos de su perfil (apúntalos en un texto `datos.txt` dentro de la carpeta)
Abre https://www.instagram.com/patriciabelex/ y revisa la bio, el enlace de la bio, las destacadas y los últimos 30 posts. Apunta tal cual lo veas, sin inventar:
1. Nombre exacto de su formación o formaciones (si hay varias, todas, y cuál parece la principal).
2. Qué se aprende (temario o módulos), en 3–5 puntos cortos.
3. Para quién es (principiantes, profesionales…).
4. Qué se llevan al terminar (certificado, material, prácticas, kit…).
5. Precio, fechas, modalidad (presencial/online) y ciudad, si aparecen.
6. Enlace de la bio y a dónde lleva (web, WhatsApp, Linktree…), con la URL.
7. Nombre de 1–3 alumnas que hayan dejado una opinión, con su frase textual.
8. Colores de su marca (los que más repite en portadas de destacadas y posts), en hexadecimal si puedes.
9. Qué palabra o frase usa ella para que le escriban (por ejemplo, «escríbeme INFO»), si la usa.
Si un dato no aparece, escribe «no aparece». No lo deduzcas.

## 2. Reglas de composición (muy importante, aplícalas a TODAS las imágenes)
- El texto de cada story va en una zona fija: ARRIBA (de 250 px a ~650 px desde arriba) o ABAJO (de ~1300 px a 1670 px). En esa zona hay un degradado negro.
- El elemento clave de la foto (la cara, las manos trabajando, el resultado) tiene que quedar en la zona CONTRARIA al texto, donde no hay texto ni degradado. Nunca una cara debajo del texto.
- Stories con texto ARRIBA → foco en la mitad de ABAJO: S1, S3, S4, S7.
- Stories con texto ABAJO → foco en la mitad de ARRIBA: S2, S6.
- Fotos nítidas, luz natural o de estudio, sin texto, sin marcas de agua, sin logos de otras marcas.

## 3. Imágenes que necesito

**S1.jpg · Gancho (texto arriba, foco abajo).** Un resultado terminado de su propio trabajo, sacado de sus posts (el más bonito y nítido). Primer plano del resultado en la mitad de abajo.

**S2.jpg · El problema (texto abajo, foco arriba).** De Pinterest. Busca «girl watching makeup tutorial phone», «chica frustrada tutorial móvil» o «beauty tutorial phone at home». Una chica en casa mirando un tutorial en el móvil, con cara de duda. Cara y móvil en la mitad de arriba. Aquí no tiene que salir Patricia.

**S3.jpg · La solución (texto arriba, foco abajo).** Una foto real de Patricia trabajando o enseñando, de su Instagram. Si no hay ninguna que cumpla la regla de composición, busca en Pinterest «beautician teaching class», «makeup artist working studio vertical» o «esthetician training student», y haz la versión con su cara (punto 4) → `S3_IA.jpg`.

**S4.jpg · Qué incluye (texto arriba, foco abajo).** Una clase o formación con alumnas practicando, de sus posts o destacadas de formación. Si no hay, Pinterest «beauty academy class students practicing» o «makeup course students», sin cara reconocible de nadie famoso.

**S5_testimonio.png · Prueba.** Captura de pantalla de un mensaje u opinión real de una alumna, de sus destacadas (reseñas, opiniones, alumnas). Recorta solo el mensaje. No la edites ni cambies el texto.

**S6.jpg · Para quién es (texto abajo, foco arriba).** Patricia con una clienta o alumna, de su Instagram. Si no hay, Pinterest «beautician with happy client salon» y versión con su cara (punto 4) → `S6_IA.jpg`. Caras en la mitad de arriba.

**S7.jpg · Llamada a la acción (texto arriba, foco abajo).** Patricia sonriendo a cámara en su estudio, de su Instagram. Si no hay, una foto de su estudio o de su espacio de trabajo. Ella en la mitad de abajo.

**Además:** guarda su foto de perfil (`perfil.jpg`) y 3 fotos donde se le vea bien la cara, de frente y con buena luz (`cara1.jpg`, `cara2.jpg`, `cara3.jpg`). Sirven de referencia para el punto 4.

## 4. Versión con su cara (solo si en el punto 3 no hay foto real que sirva)
- Usa el generador de imágenes de ElevenLabs (elevenlabs.io → Image & Video), con un modelo que admita imágenes de referencia.
- Sube la referencia de Pinterest + `cara1.jpg`, `cara2.jpg` y `cara3.jpg`.
- Prompt para el editor: «Replace the woman in the first image with the woman shown in the reference photos. Keep exactly the same pose, framing, clothing style, hands, lighting, background and camera angle. Photorealistic, natural skin texture, vertical 9:16, no text, no watermark.»
- Haz una sola generación por imagen, para no gastar créditos.
- Si el parecido no es claro o hay manos o caras deformes, no la guardes y apúntalo en `datos.txt`.
- Estas imágenes son solo para la muestra privada que vamos a enseñar a Patricia. No se publican sin su visto bueno.

## 5. Al terminar
Dame un resumen con:
- La lista de archivos de la carpeta y, para cada uno, de dónde salió (URL del post de Instagram o del pin de Pinterest) y si es real o `_IA`.
- Todo lo que apuntaste en `datos.txt`.
- Lo que no pudiste conseguir.
