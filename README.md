# 📄 CVAssembler — Framework modular para generar CVs en Markdown y PDF

**CVAssembler** es una herramienta modular escrita en **Python** que permite **construir, unificar y exportar** CVs profesionales a partir de **secciones** independientes escritas en Markdown.

Incluye **herramientas CLI** para automatizar la generación del documento y su exportación a PDF, utilizando **`typer`**, **`pypandoc`** y **`xelatex`**.

---

## 🚀 Características principales

* 🧩 **Secciones modulares** → perfiles, educación, experiencia, habilidades, proyectos…
* 📦 **Recursos incluidos** → secciones Markdown predeterminadas y plantilla de referencia integradas en el paquete.
* 🛠️ **Core en Python** para unir secciones y exportar documentos.
* ⚙️ CLI instalable → comandos independientes para generar el CV y exportarlo a PDF.
* 📄 Generación en Markdown y PDF → permite generar primero el documento Markdown y exportarlo posteriormente.
* 🔄 **CI/CD integrado** (GitHub Actions).
* 🧪 **Tests automáticos** con pytest + ruff.

>[Ver todo](docs/CHANGELOG.md)

---

## 📂 Estructura del repositorio

```text
CVAssembler/
├── core/
│   ├── resources/
│   │   ├── sections/       # Secciones Markdown predeterminadas
│   │   └── templates/      # Plantilla de referencia
│   ├── builder.py          # Construcción del CV
│   ├── parser.py           # Procesamiento de secciones
│   └── exporter.py         # Exportación de documentos
├── scripts/                # Comandos CLI
├── agent-skill/            # Agent Skill de CVAssembler
├── tests/                  # Pruebas automáticas
├── docs/                   # Documentación
├── output/                 # Archivos generados
└── .github/workflows/      # CI/CD (lint, tests y generación PDF)
```

---

## 🧠 ¿Cómo funciona?

CVAssembler dispone de comandos CLI independientes (**`cv2me`**, **`pdf2me`**) que permiten generar el CV en **Markdown** y exportarlo posteriormente a **PDF**.

### 1. Generar el CV en Markdown

Este comando combina las secciones Markdown predeterminadas incluidas en el paquete y genera el CV:

```bash
cv2me
# output/CV.md
```

También permite utilizar un directorio propio de secciones y personalizar las rutas:

```bash
cv2me --sections my_sections/ --md-output output/CV.md
```

Cuando se proporciona `--sections`, se utiliza ese directorio en lugar de las secciones predeterminadas.

### 2. Exportar el CV a PDF

Este comando utiliza el Markdown generado anteriormente y genera:

```bash
pdf2me
# output/CV.pdf
```

También permite especificar los archivos de entrada y salida:

```bash
pdf2me --input output/CV.md --output output/
```

### 3. Generar un CV completo (merge + export)

Primero genera el Markdown y después realiza automáticamente la exportación a PDF:

```bash
cv2me --pdf
# output/CV.md
# output/CV.pdf
```

---

## 🎨 Plantillas

El paquete incluye una plantilla Markdown de referencia:

**`core/resources/templates/default.md`**

Contiene una estructura orientativa para organizar la información de un CV, con placeholders como:

```text
{{nombre_completo}}
{{email}}
{{experiencia}}
{{habilidades_tecnicas}}
```

Actualmente, esta plantilla no está integrada en el flujo automático de generación de CVs.

La generación utiliza directamente las secciones Markdown almacenadas en `core/resources/sections/`.

---

## 🔧 Comandos disponibles

| Comando | Función |
|:------:|:-------:|
| `cv2me` | Combina las secciones Markdown y genera el CV |
| `pdf2me` | Exporta a PDF un documento Markdown existente |
| `cv2me --pdf` | Genera el Markdown y lo exporta automáticamente a PDF |

Estos comandos se registran durante la instalación del proyecto y pueden ejecutarse desde cualquier directorio.

---

## 🧪 Tests automáticos

* CI ejecuta:
  * **`Ruff`** (lint).
  * **`Pytest`** (tests unitarios).

* Se prueban:
  * Unión de secciones.
  * Parser de secciones.
  * Exporter con mocking de **`pypandoc`**.

---

## 🔄 CI/CD (GitHub Actions)

### CI — Lint + Tests

* Ejecuta automáticamente:
  * Comprobación de código con Ruff.
  * Test suite con pytest.
* Comprueba compatibilidad con Python **3.12, 3.13 y 3.14**.

### CD — Build Artifacts

* Genera el CV en **Markdown** y **PDF** mediante `cv2me` y sus parámetros adicionales.
* Publica los archivos generados como artefactos descargables.

---

## 📦 Ejemplo de datos

El paquete incluye secciones Markdown predeterminadas con contenido genérico de ejemplo.

Los usuarios pueden utilizar estas secciones como referencia o proporcionar su propio directorio mediante `--sections`.

---

## 🧰 Requisitos

* Python **3.12** o superior.
* Dependencias de Python:
  * `typer`
  * `pypandoc`

* Para exportar a PDF:
  * Pandoc.
  * XeLaTeX (distribución LaTeX).
  * Fuentes DejaVu Serif, DejaVu Sans y DejaVu Sans Mono.

Las dependencias de Python se instalan automáticamente al instalar el proyecto. Las herramientas externas necesarias para generar PDF deben instalarse por separado.

---

## 🛠️ Instalación

### Desde PyPI

```bash
python -m pip install cvassembler
```

Una vez instalado, tendrás disponibles los comandos `cv2me` y `pdf2me`.

### Desde el repositorio

Clona el repositorio:

```bash
git clone https://github.com/pvpeuve/CVAssembler.git
cd CVAssembler
```

Crea y activa un entorno virtual:

```bash
python -m venv .venv
```

En Linux / macOS:

```bash
source .venv/bin/activate
```

En Windows:

```powershell
.venv\Scripts\activate
```

Instala el proyecto con sus herramientas de desarrollo:

```bash
python -m pip install -e ".[dev]"
```

---

## 📄 Licencia

Este proyecto está bajo licencia MIT.

Puedes usarlo, modificarlo y adaptarlo libremente.

---

## 🤝 Contribuciones

Pull requests y mejoras son bienvenidas.