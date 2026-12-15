CONTEXTO DE INGENIERÍA Y DIRECCIÓN — JLDYNAMICS CORPORATE (2026)
📋 VISIÓN GENERAL Y POSICIONAMIENTO
JLDynamics se posiciona como una firma de ingeniería de software premium, especializada en aplicaciones utilitarias de alta fidelidad, simuladores avanzados y ciberseguridad aplicada al entorno web y perimetral.
Propósito: Empresa de desarrollo de software, automatización y seguridad física/lógica.
Enfoque de Diseño: Cyber-Luxury (Fondo ultra-oscuro #05050A, contrastes de neón Cyan #00E5FF y Purple #7000FF, efectos de cristal/glassmorphism con bordes difuminados y animaciones fluidas que simulan telemetría táctica).
Enfoque Técnico: Vanilla Stack (HTML5 + CSS3 + Vanilla JS puro sin frameworks) para optimizar el rendimiento al 100% y facilitar el despliegue inmediato en entornos móviles e híbridos (como contenedores de Termux o WebViews).
Despliegue: GitHub Pages → https://jldynamics-glitch.github.io/jldynamics-corporate/
ESTRUCTURA DE PRIORIDADES DEL ECOSISTEMA
LandingPage/
├── index.html                 # Core: Landing corporativa, selector de temas y modales dinámicos (CSS + JS inline principal)
├── styles.css                 # Arquitectura de estilos (Temas e interacciones táctiles globales)
├── script.js                  # Lógica de interacción global y micro-animaciones
├── contexto.md                # ⬅️ ESTE ARCHIVO (guía de ingeniería y contexto de negocio)
├── README.md
├── .gitignore
│
├── assets/
│   └── logo.png               # Logo corporativo
│
├── css/styles.css             # Respaldo de estilos globales
├── js/main.js                 # Respaldo de lógica global (vacío)
│
├── portafolio/
│   ├── index.html             # Espacio reservado para proyectos adicionales
│   └── paginas_web/
│       ├── BANCO DE PREGUNTAS ENFERMERIA CACES (1) 2023.pdf
│       └── simulador/         # 🩺 Simulador ENF (identidad visual clínica, login de acceso)
│           ├── index.html
│           └── preguntas.js
│
├── productos/
│   ├── bjj-timer/             # 🥋 BJJ Timer Pro - Temporizador de combate táctico
│   │   ├── index.html
│   │   ├── styles.css
│   │   ├── script.js
│   │   ├── privacy.html
│   │   └── terms.html
│   │
│   ├── Metrikka/              # 📊 Metrikka - Simulador Financiero Snowball (Lead Magnet)
│   │   ├── index.html
│   │   ├── styles.css
│   │   ├── script.js
│   │   ├── privacy.html
│   │   └── terms.html
│   │
│   └── TutorMando/            # 🔒 Tutor al Mando - Consola de Control Parental Estricto
│       ├── index.html
│       ├── styles.css
│       ├── script.js
│       ├── privacy.html
│       └── terms.html
│
├── privacy.html               # Política de privacidad general
├── terms.html                 # Términos y condiciones generales
└── cookies.html               # Política de cookies
SISTEMA DE DISEÑO Y PERSONALIZACIÓN (CYBER-LUXURY)
Paleta de Colores y Estilos
Fondo base: Ultra-oscuro (#05050A / #0A0A10).
Tema por defecto (Dark/Cyber): Acentos en Cyan #00E5FF y Púrpura #7000FF.
Efectos visuales: Bordes con gradientes finos, cajas reflectantes tipo cristal con desenfoque de fondo (backdrop-filter: blur), y sombras sutiles con efecto de luz de neón (glow).
Tipografía: Plus Jakarta Sans o Montserrat de alta legibilidad.
Lógica de Temas Dinámicos
Guardado y persistencia a través de localStorage (jldynamics-theme).
Botones de selección de temas (data-swatch) accesibles en el Header.
Inyección directa del atributo data-theme en la etiqueta de apertura <html> para evitar parpadeos visuales en la recarga del sitio.
🎯 ENFOQUE ESTRATÉGICO POR PRODUCTO
1. 🥋 BJJ Timer Pro (Plataforma Deportiva Táctica)
Propósito: El temporizador de combate definitivo para Jiu-Jitsu Brasileño, Judo y grappling.
Enfoque Comercial: Ofrecer personalización premium bajo demanda (marca blanca, logo y colores personalizados de la academia) para profesores y gimnasios de artes marciales.
Flujo de Usuario Dinámico:
Control de tiempos estricto para ciclos de Preparación (ej. cuenta atrás de 10 segundos), Lucha activa (combate) y Descanso intermedio.
Alertas auditivas nítidas de alta frecuencia optimizadas para tatamis con ruido ambiental elevado.
Simulador rápido de combate integrado directamente en el portal corporativo mediante modales interactivos de 10s.
2. 📊 Metrikka (Gestión Financiera - Método Snowball)
Propósito: Simulador financiero estratégico orientado a deudores y profesionales para estructurar planes rápidos de amortización e inyección de excedentes de capital.
Funcionalidad Crítica:
Simulador Interactivo: Recibe inputs dinámicos de costos, pasivos y activos netos del usuario. Calcula automáticamente el tiempo restante para "Deuda Cero" priorizando amortizaciones con el método de Bola de Nieve (Snowball).
Exportador Inteligente: Botón "Exportar Prompt de Auditoría" que copia un reporte estructurado y anónimo directamente al portapapeles, permitiendo analizar los datos en cualquier IA (como DeepSeek, ChatGPT, etc.).
3. 🔒 Tutor al Mando (Consola de Mediación Digital Familiar)
Propósito: Una suite interactiva y rigurosa de control parental físico-lógico que permite restringir el uso excesivo de dispositivos en menores de edad.
Funcionalidad Crítica:
Smartphone Virtual Interactivo: Una maqueta interactiva que reacciona en tiempo real a los cambios configurados por el padre (modificación de textos de advertencia o bloqueo, selección de colores de acento y activación de checkboxes para restringir o permitir redes sociales/juegos).
4. 🩺 Simulador ENF (Simulador de Examen de Enfermería — Banco CACES 2023)
Ubicación: `portafolio/paginas_web/simulador/index.html`
Propósito: Simulador interactivo de práctica para el examen de Enfermería basado en el Banco de Preguntas CACES 2023 (1200 preguntas × 4 opciones). Permite configurar la sesión por tipo de ítem, cantidad de preguntas, modo aleatorio, inclusión de ítems en revisión y corrección inmediata; incluye anillo de progreso de aciertos, feedback por pregunta y revisión detallada al finalizar.
Identidad visual propia (CLÍNICA/MÉDICA — NO hereda la estética Cyber-Luxury): al tratarse de un encargo del área de salud/enfermería, este módulo rompe deliberadamente con la paleta oscura de JLDynamics y adopta una estética clínica clara e institucional.
- Fondo base: tonos claros `#F4F7FB` / `#EBF3FA`.
- Tarjetas: `#FFFFFF` con borde `#DCE6F2`, sombra suave `0 10px 28px rgba(15,23,42,.06)` y `border-radius: 20px`.
- Azul médico (primario): `#0284C7` (hover `#0369A1`).
- Esmeralda/teal (acento y estados correctos): `#059669` / `#0D9488`.
- Texto: `#0F172A` / muted `#475569`; correcto `#10B981`/`#065F46`; incorrecto `#EF4444`/`#991B1B`.
- Topbar translúcida clara `rgba(255,255,255,.92)` con `backdrop-filter: blur(12px)` y `theme-color #0284C7`.
- Aclaración clave: este módulo NO debe recibir los acentos neón Cyan/Purple ni el fondo `#05050A` del resto del ecosistema; su coherencia visual es independiente y responde al contexto sanitario.
🛡️ DIRECTRICES DE CIBERSEGURIDAD Y RENDIMIENTO (AUDITORÍA LOCAL)
Para garantizar un código blindado contra exploits del lado del cliente en todas las páginas, cualquier cambio realizado en los archivos del repositorio debe apegarse estrictamente a las siguientes directivas:
1. Prevención estricta de inyecciones XSS (Cross-Site Scripting)
Regla de oro: Queda terminantemente prohibido el uso de innerHTML o document.write cuando se manejen, inyecten o muestren datos introducidos libremente por el usuario en formularios o simuladores.
Solución segura: Reemplazar por textContent, innerText, o en su defecto, crear elementos del DOM dinámicamente mediante document.createElement() asignando las propiedades de forma estructurada.
2. Sanitización de Datos Locales
Cualquier dato extraído de localStorage (como la clave del tema o preferencias del timer) debe parsearse o sanitizarse adecuadamente para evitar ataques de inyección persistente en el navegador del cliente.
3. Optimización Táctil (Móvil / Termux / Webview)
Toda interacción de control (timers, modales, pestañas de arquitectura, sliders y botones de reinicio) debe configurarse para responder instantáneamente tanto a clics como a eventos táctiles (touchstart, touchend).
Tamaño de objetivo de tap mínimo de 48px x 48px en botones interactivos y elementos de menú para asegurar usabilidad fluida en dispositivos móviles sin toques accidentales.

---

# 🩺 ESTADO ACTUAL DE TRABAJO — SIMULADOR ENF

> Esta sección refleja el estado del módulo **Simulador ENF** en el punto actual de
> desarrollo. El rediseño clínico, el enlace en el `index.html` raíz y el login de
> acceso rápido están completados. La autenticación real en servidor y la base de
> datos quedan planificadas para una fase futura.

## Ubicaciones clave
- **Raíz del proyecto:** `C:\Users\luimi\Documents\jldynamics\LandingPage`
- **Carpeta obligatoria del simulador:** `portafolio/paginas_web/simulador`
- **PDF real (banco CACES):** `portafolio/paginas_web/BANCO DE PREGUNTAS ENFERMERIA CACES (1) 2023.pdf`
  - *El nombre real del archivo es `...2023.pdf`, NO `...2023_2.pdf`.*
  - **Sin clave de respuestas ni justificaciones en el PDF:** el documento solo contiene
    enunciado + 4 opciones por pregunta. No trae marcada la opción correcta ni explicación.

## Autenticación de acceso (presentación de hoy)
- **Tipo:** login de acceso rápido, validado **íntegramente en el cliente** (JavaScript).
- **Credenciales de demostración:**
  - Correo: `anderson@gmail.com`
  - Contraseña: `enfermero2027`
- **Comportamiento:**
  - El contenido del simulador permanece oculto (`#appRoot[hidden]`) hasta autenticarse.
  - Al validar correctamente, se guarda un flag de sesión en `sessionStorage`
    (`enf_sim_auth = '1'`, lectura protegida con `try/catch`) y se muestra la app.
  - Con la sesión activa, se entra directo sin volver a pedir credenciales.
  - Credenciales incorrectas muestran un aviso inline (`#loginError`) sin exponer datos.
- **Seguridad:** el login usa `textContent`/`createElement` (sin `innerHTML` ni
  `document.write`) y cumple las directrices de abajo.
- **Nota de alcance:** esta autenticación es **solo para la presentación de hoy**.
  La **base de datos** y la **autenticación en servidor** (hash de contraseñas,
  sesiones/tokens, control de acceso real) quedan **planificadas para una fase futura**;
  las credenciales actuales viven en el código de cliente y no deben considerarse seguras
  para producción.

## Estado de las tareas

### T1 — Extracción del PDF a JSON
- Script temporal: `parse_caces.py` (en la raíz). Se elimina al validar el JSON.
- **Estado:** COMPLETADA, a falta de que el usuario la valide. `python parse_caces.py --validar` → OK.
  - 1200 preguntas × 4 opciones. Tipos: simple 988, combinacion 119, relacion 46, orden 24, completar 23.
  - 67 con `revision=true` (relaciones/ítems ambiguos y la id 1127, que tiene la opción repetida
    en el propio PDF). 4 enunciados de más de 900 caracteres (318, 319, 429, 578).
  - Reproducible: mismo PDF → mismo JSON.
- Puntos que estaban pendientes (ya resueltos):
  - ✅ La lógica `next_statement`: tras 4 viñetas, la 4.ª solo se une con la línea siguiente
    si quedó cortada (77 casos revisados a mano, todos correctos).
  - ✅ El enunciado de la **primera** pregunta (tuberculina, se extrae bien) (texto antes del primer `Respuestas:`, tras el
    bloque de confidencialidad que termina en `2023)."`).
- Datos confirmados del PDF: **1200 bloques `Respuestas:`**, máximo **4 viñetas** entre
  ellos → 1200 preguntas × 4 opciones.
- `respuesta_correcta` quedará en `0` por defecto y `justificacion` como texto neutro,
  dado que el PDF no incluye clave.
- Salida objetivo: `portafolio/paginas_web/simulador/preguntas.json` (UTF-8).

### T2 — Creación de `portafolio/paginas_web/simulador/index.html`
- **Estado:** COMPLETADA.
  - Rediseño clínico/médico aplicado: paleta clara (`#F4F7FB`/`#FFFFFF`), azul médico
    `#0284C7`, esmeralda/teal `#059669`/`#0D9488`; `theme-color #0284C7`, anillo de progreso
    `#0284C7 → #0D9488`, topbar translúcida clara con `backdrop-filter: blur(12px)`,
    tarjetas `border-radius: 20px`, objetivos táctiles de 48px.
  - Identidad visual independiente de la estética Cyber-Luxury (ver sección de producto 4).
  - **Login de acceso rápido añadido** (`#authGate` + `#appRoot[hidden]`): credenciales
    `anderson@gmail.com` / `enfermero2027`, sesión en `sessionStorage`, sin `innerHTML`.
  - **Topbar:** translúcida clara; incluye botón **Cerrar sesión** (`#btnLogout`). El antiguo
    enlace `← JLDynamics` (`a.back-link`) fue **retirado** de momento (ver T5).
  - JS del quiz preservado y validado (`node --check` OK); HTML bien formado.

### T3 — Actualización del `index.html` raíz
- **Estado:** COMPLETADA. En `#triada-estrategica` → `<!-- COLUMNA 2: PÁGINAS WEB PREMIUM -->`
  se reemplazó únicamente el primer `<div class="triada-space-available">` (bajo
  "Medivital Ambato") por el bloque `<!-- Simulador ENF -->`, apuntando a
  `portafolio/paginas_web/simulador/index.html`. El segundo espacio disponible y el resto
  del archivo quedaron intactos.

### T4 — Corrección: el simulador "no arrancaba" desde GitHub Pages
- **Estado:** CORREGIDO.
- **Síntoma (reportado por el usuario):** al abrir el simulador desde el enlace de GitHub
  Pages, se entra al sistema (login OK), pero tras seleccionar los parámetros de evaluación
  (tipo, cantidad, aleatorio, etc.) y pulsar "Iniciar Simulador", **la sesión no arranca**:
  no aparece la pantalla de la primera pregunta.
- **Causa raíz:** la hoja de estilos define `#quiz{display:none}` y `#results{display:none}`.
  La función `showSection(name)` de `portafolio/paginas_web/simulador/index.html` usaba
  `n.style.display = (s === name) ? '' : 'none'`. Poner `''` (cadena vacía) **no sobreescribe**
  la regla CSS: elimina el estilo inline y la regla de la hoja de estilos (`display:none`)
  vuelve a ganar, de modo que `#quiz` seguía oculto. La lógica del quiz y el banco de
  preguntas estaban bien; el fallo era solo de visibilidad.
- **Solución aplicada:** `showSection` ahora asigna explícitamente
  `n.style.display = (s === name) ? 'block' : 'none'`, de modo que la sección activa siempre
  se muestra y las demás se ocultan.
- **Verificación:** la lógica `showSection`/`startSession`/`normalize` se validó en Node con
  los 1200 ítems reales; `node --check` OK. Tras el arreglo, las secciones `config → quiz →
  results` se alternan correctamente.

### T5 — Ajuste de UI: eliminado el botón "← JLDynamics" del topbar
- **Estado:** HECHO.
- **Motivo:** en la presentación no se necesita; se quita de momento.
- **Cambio:** en el `<header class="topbar">` se eliminó el enlace `a.back-link`
  (`← JLDynamics`). El contenedor `.topbar-actions` conserva únicamente el botón
  **Cerrar sesión** (`#btnLogout`). El resto del topbar (logo/marca que enlaza a la raíz) y la
  lógica de login/logout quedan intactos.
- **Nota:** la regla CSS `.back-link` se conserva en la hoja por si se reutiliza en el futuro.

### T6 — Cierre de sesión (logout)
- **Estado:** HECHO (añadido como parte del topbar).
- Botón **Cerrar sesión** (`#btnLogout`): limpia `sessionStorage` (`enf_sim_auth`), oculta la
  app (`#appRoot[hidden]`), vuelve a mostrar el login (`#authGate`) y enfoca el correo.
  Función `clearAuthed()` protegida con `try/catch`. Sin `innerHTML`.

## ⚠️ Incidencia de codificación (pendiente) — acentos corruptos en el banco
- **Observación:** el texto extraído del PDF quedó con **mojibake** (caracteres mal decodificados):
  tanto `preguntas.json` como `preguntas.js` contienen acentos corruptos, p. ej.
  `"�u�l es correcta con relaci髇"` en lugar de `"¿Cuál es correcta con relación"`.
  La causa es una **discrepancia de codificación** durante la extracción (el PDF/flujo se
  decodificó como GBK/CP936 en vez de UTF-8/cp1252).
- **Impacto:** es solo **cosmético** (la funcionalidad del simulador NO se ve afectada; los
  enunciados y opciones se muestran, pero con acentos/·símbolos degradados). El arreglo del
  "no arranca" (T4) es independiente de esto.
- **Acción recomendada (fase futura):** re-extraer el PDF con la codificación correcta y
  regenerar `preguntas.json` (UTF-8) y `preguntas.js` (`window.PREGUNTAS = [...]`).
  Nota: el PDF puede no ser texto embebido estándar; habrá que confirmar la fuente real de
  la corrupción antes de re-generar.

## 🚧 Próximas mejoras de UI (solicitadas por el usuario — PENDIENTES)
> El usuario quiere un acabado **profesional** con navegación por pestañas/menús
> desplegables tanto arriba como abajo. Aún **no implementado**; queda documentado como
> backlog para la siguiente iteración.

### Barra superior (menú/pestañas)
- **Dashboard**
- **Simulador**
- **Vista Docente**

### Barra inferior (navegación tipo tab bar móvil)
- **Inicio**
- **Temario**
- **Simulacro**
- (y afines, p. ej. "Vista Docente" si aplica) — con acabado profesional, respetando el área
  táctil mínima de 48px y la estética clínica del módulo.

### Notas de diseño para T6/UI
- Todo lo nuevo debe respetar la **identidad clínica** del Simulador ENF (NO heredar el neón
  Cyber-Luxury), la **sanitización XSS** (`textContent`/`createElement`, sin `innerHTML`) y
  los **objetivos táctiles de 48px**.
- "Vista Docente" / "Temario" / "Dashboard" implican nuevas vistas dentro del mismo
  `index.html` (secciones ocultas que se muestran con el mismo patrón de `showSection`).

## Notas / decisiones
- El módulo Simulador ENF se mantiene con identidad visual clínica propia; no hereda la
  estética oscura/neón del resto del sitio.
- El login actual es de presentación (cliente). La autenticación en servidor y la base de
  datos se abordarán en una fase futura.
- El botón "← JLDynamics" del topbar fue retirado de momento (T5); puede reponerse cuando se
  defina la navegación superior definitiva (Dashboard/Simulador/Vista Docente).
- El módulo puede evolucionar a una app de una sola página con varias vistas (Dashboard,
  Simulador, Vista Docente, Temario, Modal/Simulacro) usando `showSection` extendido.
