# Posture AI

Sistema de análisis de postura en tiempo real para ejercicios (principalmente sentadilla/peso muerto) usando **MediaPipe + TensorFlow**. Captura video de cámara, extrae landmarks corporales, ejecuta inferencia con un modelo `.keras` y muestra feedback visual (y por voz) sobre errores de técnica.

## Estado del proyecto

Este repositorio fue modernizado para Python **3.10+** con una arquitectura más mantenible:

- Código principal movido a paquete `src/posture_ai`.
- Punto de entrada CLI (`posture-ai`).
- Configuración de proyecto con `pyproject.toml`.
- Dependencias limpiadas y actualizadas.
- Mejor manejo de errores al cargar modelo y cámara.

---

## Requisitos

- Python 3.10-3.12 (Python 3.13 no soportado por esta app actualmente)
- Webcam funcional
- Modelo entrenado (`Model_v3.keras` por defecto)

> Nota: TensorFlow puede requerir librerías del sistema (según SO/GPU).

---

## Instalación rápida

### 1) Clonar repositorio

```bash
git clone <URL_DEL_REPO>
cd testeopopos
```

### 2) Verificar versión de Python

```powershell
python --version
```

Debe ser **3.10, 3.11 o 3.12**. Si sale 3.13, instala Python 3.12 y úsalo explícitamente con `py -3.12`.

### 3) Crear entorno virtual

**Linux/macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**
```powershell
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4) Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Opcional (modo paquete editable):

```bash
pip install -e .
```

---

## Ejecución

> ⚠️ Importante: `python` sin argumentos solo abre el intérprete interactivo y **no ejecuta** la app.

### Opción A: entrada rápida para local (recomendada)

```bash
python main.py --model Model_v3.keras --camera-index 0
```

### Opción B: CLI por módulo (requiere instalar el paquete editable)

```bash
pip install -e .
python -m posture_ai.cli --model Model_v3.keras --camera-index 0
```

Si instalaste con `pip install -e .`:

```bash
posture-ai --model Model_v3.keras --camera-index 0  # disponible tras `pip install -e .`
```

### Opción C: Script legacy compatible

```bash
python app_squat.py --model Model_v3.keras --camera-index 0
```

Salir con tecla `q`.

---

## Estructura del proyecto

```text
.
├── src/
│   └── posture_ai/
│       ├── app.py          # Orquestación principal (captura + inferencia)
│       ├── cli.py          # Interfaz por línea de comandos
│       ├── config.py       # Configuración tipada
│       ├── features.py     # Extracción de features desde landmarks
│       ├── feedback.py     # Lógica de mensajes/overlay
│       ├── speech.py       # Text-to-speech
│       └── vision.py       # Procesamiento de frames con MediaPipe
├── app_squat.py            # Wrapper backward-compatible
├── SquatPosture.py         # Compatibilidad parcial legacy
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## Ejemplo de uso

```bash
python -m posture_ai.cli --model Model_v3.keras --camera-index 1 --min-detection 0.6 --min-tracking 0.6
```

Parámetros:

- `--model`: ruta al modelo Keras.
- `--camera-index`: índice de la cámara (0, 1, ...).
- `--min-detection`: confianza mínima de detección de pose.
- `--min-tracking`: confianza mínima de tracking de pose.

---

## Guía para quien descarga el proyecto por primera vez

1. Clona el repositorio.
2. Entra al directorio del proyecto.
3. Crea y activa entorno virtual.
4. Instala dependencias.
5. Verifica que exista `Model_v3.keras` en la raíz (o usa `--model` con otra ruta).
6. Ejecuta `python main.py --model Model_v3.keras --camera-index 0` (sin instalar paquete).
7. Presiona `q` para cerrar.

---

## Mejoras futuras sugeridas

- Exponer API REST con FastAPI para inferencia remota.
- Añadir tests automáticos de extracción de features con fixtures de landmarks.
- Versionar modelos y métricas de entrenamiento con MLflow/DVC.
- Separar totalmente scripts legacy a carpeta `legacy/`.
- Internacionalizar mensajes de feedback (ES/EN).



## Solución de problemas (Windows)

- Si escribes `python` y “no pasa nada”, en realidad entraste al REPL de Python.
  - Sal con `exit()` o `Ctrl+Z` + Enter.
  - Ejecuta un script completo, por ejemplo:

```powershell
python main.py --model Model_v3.keras --camera-index 0
```

- Si falla por cámara:
  - Prueba `--camera-index 1` o `--camera-index 2`.
  - Cierra otras apps que estén usando la webcam (Zoom/Teams/Navegador).

- Si falla por modelo inexistente:
  - Verifica que `Model_v3.keras` esté en la raíz del proyecto o pasa ruta explícita con `--model`.


- Si aparece `AttributeError: module "mediapipe" has no attribute "solutions"`:
  - Tu entorno de Python probablemente está en una versión no soportada por la API clásica de MediaPipe (ej: 3.13).
  - Solución recomendada: usar Python 3.10-3.12 en un entorno virtual nuevo e instalar nuevamente requisitos.

- Si aparece `[ERROR] Fallo inesperado: No module named 'mediapipe.python'` o cualquier error indicando que no existe `mediapipe.solutions`:
  - Estás en una variante de MediaPipe/Python no compatible con la API clásica de Pose.
  - Usa Python 3.12 (o 3.10/3.11), crea un venv nuevo y reinstala dependencias:

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\Activate.ps1
pip install -U pip
pip install -r requirements.txt
python main.py --model Model_v3.keras --camera-index 0
```


- Si ejecutas `python app.py` y falla, es normal: ese archivo no existe en esta versión. Usa `python main.py` o `python app_squat.py`.
