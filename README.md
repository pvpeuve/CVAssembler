# 📄 CVAssembler — Framework modular para generar CVs en Markdown y PDF

**CVAssembler** es una herramienta modular escrita en **Python** que permite **construir, unificar y exportar** CVs profesionales a partir de **secciones** independientes escritas en Markdown.

Incluye **herramientas CLI** para automatizar la generación del documento y su exportación a PDF, utilizando **`typer`**, **`pypandoc`** y **`xelatex`**.

---

## 🚀 Características principales

* 🧩 **Secciones modulares** (**`sections/`**) → perfiles, educación, experiencia, habilidades, proyectos…
* 🛠️ **Core en Python** para unir secciones y exportar a PDF/HTML
* ⚙️ CLI instalable → comandos independientes para generar el CV y exportarlo a PDF.
* 📄 Generación en Markdown y PDF → permite generar primero el documento Markdown y exportarlo posteriormente.
* 🔄 **CI/CD integrado** (GitHub Actions)
* 🧪 **Tests automáticos** con pytest + ruff

>[Ver todo](docs/CHANGELOG.md)

---

## 📂 Estructura del repositorio

```bash
CVAssembler/
├── core/ # Lógica interna: builder, parser, exporter
├── scripts/ # Scripts de automatización CLI
├── templates/ # Plantillas base (Markdown)
├── sections/ # Secciones modulares del CV
├── output/ # Archivos generados (.md / .pdf)
├── certificates/ # Certificados opcionales del usuario
├── tests/ # Pruebas automáticas
├── docs/ # Documentación (changelog, etc.)
└── .github/workflows/ # CI/CD (lint, tests, demo PDF)
```

---

## 🧠 ¿Cómo funciona?

CVAssembler dispone de comandos CLI independientes (**`cv2me`**, **`pdf2me`**) que permiten generar el CV en **Markdown** y exportarlo posteriormente a **PDF**.

### 1. Generar el CV en Markdown
Este comando combina las secciones Markdown de sections/ y genena el CV en Markdown.
```bash
cv2me
# output/CV.md
```
También permite personalizar las rutas:
```bash
cv2me --sections sections/ --md-output output/CV.md
```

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

El repositorio incluye una plantilla Markdown de referencia:
**`templates/default.md`**
Contiene una estructura orientativa para organizar la información de un CV, con placeholders como:
```bash
{{nombre_completo}}
{{email}}
{{experiencia}}
{{habilidades_tecnicas}}
```
Actualmente, esta plantilla no está integrada en el flujo automático de generación de CVs.
La generación utiliza directamente las secciones Markdown almacenadas en sections/.
---

## 🔧 Comandos disponibles

| Comando | Función |
|:------:|:-------:|
| cv2me | Combina las secciones Markdown y genera el CV |
| pdf2me | Exporta a PDF un documento Markdown existente |
| cv2me --pdf | Genera el Markdown y lo exporta automáticamente a PDF |
Estos comandos se registran durante la instalación del proyecto y pueden ejecutarse desde cualquier directorio.
---

## 🧪 Tests automáticos

* CI ejecuta:
  * **`Ruff`** (lint)
  * **`Pytest`** (tests unitarios)

* Se prueban:
  * Unión de secciones
  * Parser de secciones
  * Exporter con mocking de **`pypandoc`**

---

## 🔄 CI/CD (GitHub Actions)

### CI — Lint + Tests
* Ejecuta automáticamente:
  * Formato con Ruff
  * Test suite con pytest

### CD — Build Demo CV
* Cuando CI pasa correctamente:
  * Genera un CV de demostración en Markdown y PDF
  * Publica los archivos generados como artefactos descargables

De esta forma, cada cambio puede comprobarse automáticamente y el proyecto mantiene una versión de demostración disponible.
---

## 📦 Ejemplo de datos

En la carpeta sections/ ya existe un CV completo de demostración con placeholders totalmente genéricos.

Los usuarios solo deben abrirlos y reemplazar los valores.

---

## 🧰 Requisitos

* Python **3.12** o superior
* Dependencias:
    * typer
    * pypandoc
* Exportación a PDF:
    * Pandoc
    * XeLaTeX (distribución **LaTeX**)
    * Fuentes **DejaVu Serif** y **DejaVu Sans**
Las dependencias de Python se instalan automáticamente al instalar el proyecto. Las herramientas externas necesarias para generar PDF deben instalarse por separado.
>[Ver todo](requirements.txt)

---

## 🛠️ Instalación

Clona el repositorio:
```
git clone https://github.com/pvpeuve/CVAssembler.git
cd CVAssembler
```
Crea y activa un entorno virtual:
```
python -m venv .venv
```
En Linux / macOS:
```
source .venv/bin/activate
```
En Windows:
```
.venv\Scripts\activate
```
Instala el proyecto:
```
pip install -e .
```
Una vez instalado, tendrás disponibles los comandos cv2me y pdf2me.

---

## 📄 Licencia

Este proyecto está bajo licencia MIT.
Puedes usarlo, modificarlo y adaptarlo libremente.

---

## 🤝 Contribuciones

Pull requests y mejoras son bienvenidas.
