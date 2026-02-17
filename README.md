# Posture AI

Sistema de análisis de postura en tiempo real para ejercicios (principalmente sentadilla/peso muerto) usando **MediaPipe + TensorFlow**. Captura video de cámara, extrae landmarks corporales, ejecuta inferencia con un modelo `.keras` y muestra feedback visual (y por voz) sobre errores de técnica.

## Estado del proyecto

Este repositorio fue modernizado para Python **3.12+** con una arquitectura más mantenible:

- Código principal movido a paquete `src/posture_ai`.
- Punto de entrada CLI (`posture-ai`).
- Configuración de proyecto con `pyproject.toml`.
- Dependencias limpiadas y actualizadas.
- Mejor manejo de errores al cargar modelo y cámara.

---

## Requisitos

- Python 3.12+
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

### 2) Crear entorno virtual

**Linux/macOS**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3) Instalar dependencias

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

### Opción A: CLI moderna (recomendada)

```bash
python -m posture_ai.cli --model Model_v3.keras --camera-index 0
```

Si instalaste con `pip install -e .`:

```bash
posture-ai --model Model_v3.keras --camera-index 0
```

### Opción B: Script legacy compatible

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
6. Ejecuta `python -m posture_ai.cli ...`.
7. Presiona `q` para cerrar.

---

## Mejoras futuras sugeridas

- Exponer API REST con FastAPI para inferencia remota.
- Añadir tests automáticos de extracción de features con fixtures de landmarks.
- Versionar modelos y métricas de entrenamiento con MLflow/DVC.
- Separar totalmente scripts legacy a carpeta `legacy/`.
- Internacionalizar mensajes de feedback (ES/EN).

