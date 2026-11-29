---
tipo: diseño
actualizado: 2026-11-29
---
# Sistema de color

Nota hija de [[Ecommerce MRR]]. Hecho en Figma (lámina «Cellia · Sistema de color») a partir de la paleta terracota de José. Filosofía shadcn: **escalas 50-950** que solo alimentan a **tokens con nombre** (`primary`, `muted-foreground`…). En el diseño se usan los tokens, nunca las escalas directamente.

## Escalas
| Paso | Neutral | Terracota | Arena |
|---|---|---|---|
| 50 | #FDF9F8 | #FFF4F2 | #FEF9F5 |
| 100 | #F9F4F2 | #FFE7E1 | #FBF2E9 |
| 200 | #ECE3E1 | #FDCFC3 | #FFDAB9 (Soft Apricot) |
| 300 | #DCD1CE | #F6B19F | #EACFB6 |
| 400 | #AC9E9A | #E2725B (Burnt Peach) | #D8B28E (Golden Beige) |
| 500 | #7E6F6A | #B35C44 (Terracotta Clay) | #BB9774 |
| 600 | #5E504C | #A04B2A (Burnt Sienna) | #9A795A |
| 700 | #4B3D3A | #913E24 | #785D43 |
| 800 | #2E2320 | #722F1A | #58432F |
| 900 | #201715 | #572413 | #3E3021 |
| 950 | #0F0907 | #34150A | #241B12 |

Extra: rojo-600 #C13D34 · verde-600 #397949. Neutral = grises con un toque marrón (tono del Espresso).

## Tokens (claro → oscuro)
| Token | Claro | Oscuro | Uso |
|---|---|---|---|
| background / foreground | arena-50 / neutral-900 | neutral-950 / neutral-50 | Página y texto principal |
| card / card-foreground | blanco / neutral-900 | neutral-900 / neutral-50 | Tarjetas |
| primary / primary-foreground | terracota-600 / blanco | terracota-400 / neutral-950 | Botón de compra |
| secondary / -foreground | arena-100 / neutral-800 | neutral-800 / neutral-50 | Botón secundario |
| muted / muted-foreground | neutral-100 / **neutral-600** | neutral-800 / neutral-400 | Subtextos y letra pequeña |
| accent / accent-foreground | terracota-100 / terracota-800 | neutral-800 / terracota-200 | «Más popular», opción elegida |
| destructive / -foreground | rojo-600 / blanco | rojo-600 / blanco | Errores |
| success | verde-600 | verde-600 | Checks |
| border / input / ring | neutral-200 / neutral-300 / terracota-500 | neutral-800 / neutral-700 / terracota-400 | Bordes, campos, foco |
| brand / heading | terracota-500 / terracota-700 | terracota-400 / terracota-300 | Marca y titulares en color |

- Subtextos en **neutral-600** (no 500 como shadcn): contraste 7,4:1, mejor para público 40+.
- Contrastes clave (claro): texto 16,8:1 · botón 5,9:1 · resaltado 8,3:1 · titulares 6,9:1. Todos ≥ 4,5 (AA).

## CSS para la implementación (estilo shadcn)
```css
:root {
  --background: #FEF9F5; --foreground: #201715;
  --card: #FFFFFF; --card-foreground: #201715;
  --popover: #FFFFFF; --popover-foreground: #201715;
  --primary: #A04B2A; --primary-foreground: #FFFFFF;
  --secondary: #FBF2E9; --secondary-foreground: #2E2320;
  --muted: #F9F4F2; --muted-foreground: #5E504C;
  --accent: #FFE7E1; --accent-foreground: #722F1A;
  --destructive: #C13D34; --destructive-foreground: #FFFFFF;
  --success: #397949;
  --border: #ECE3E1; --input: #DCD1CE; --ring: #B35C44;
  --brand: #B35C44; --heading: #913E24;
}
.dark {
  --background: #0F0907; --foreground: #FDF9F8;
  --card: #201715; --card-foreground: #FDF9F8;
  --popover: #201715; --popover-foreground: #FDF9F8;
  --primary: #E2725B; --primary-foreground: #0F0907;
  --secondary: #2E2320; --secondary-foreground: #FDF9F8;
  --muted: #2E2320; --muted-foreground: #AC9E9A;
  --accent: #2E2320; --accent-foreground: #FDCFC3;
  --destructive: #C13D34; --destructive-foreground: #FFFFFF;
  --success: #397949;
  --border: #2E2320; --input: #4B3D3A; --ring: #E2725B;
  --brand: #E2725B; --heading: #F6B19F;
}
```
