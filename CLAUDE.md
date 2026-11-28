# Memoria de José en Obsidian

Este repositorio es el vault de Obsidian de José. **Es tu memoria entre chats.** José lo lee en Obsidian en su PC (se sincroniza con GitHub).

## Al empezar
- El hook de inicio te muestra el [[Índice de proyectos]] y los últimos días del Diario.
- Si el chat es sobre un proyecto existente, lee su nota principal (`Proyectos/<Proyecto>/<Proyecto>.md`) y sigue sus enlaces antes de trabajar.
- Si es un proyecto o tema nuevo, créalo (ver abajo).

## Qué registrar (siempre que haya avances)
1. **Diario:** `Diario/AAAA-MM-DD.md` (hoy). Si no existe, créalo con `Plantillas/Plantilla día.md`. Arriba un **Índice** de una línea; debajo, qué hicimos, **en qué proyecto** (con [[enlace]]) y qué queda pendiente. Si ya existe, **añade** al final.
2. **Proyecto:** actualiza su nota principal: «Estado actual», «Próximos pasos» y decisiones. Actualiza las notas hijas que cambien (p. ej., la ficha de un lead).
3. **Proyecto nuevo:** carpeta `Proyectos/<Nombre>/` con nota `<Nombre>.md` (usa `Plantillas/Plantilla proyecto.md`) y añádelo al [[Índice de proyectos]].

## Reglas del vault
- **Antiacumulación:** crea una nota nueva solo si es absolutamente necesario; si no, añade a una que ya exista.
- Usa wikilinks `[[Nota]]` para enlazar. Cada nota hija enlaza a su nota principal.
- Escribe en español, frases cortas, sin relleno. Nada de datos inventados.
- **Nunca guardes contraseñas, claves de API ni datos de pago.**

## Guardar
Después de registrar:
```
git add -A && git commit -m "Diario: <resumen corto>" && git pull --rebase --autostash && git push
```
Trabaja en la rama `main` (es la que sincroniza Obsidian).

## Si te piden un resumen
Para «resúmeme el proyecto X» o «ponme al día» (p. ej., para alguien nuevo en la empresa): lee la nota principal del proyecto, sus enlaces y las entradas del Diario que lo mencionan, y resume estado, decisiones y pendientes.
