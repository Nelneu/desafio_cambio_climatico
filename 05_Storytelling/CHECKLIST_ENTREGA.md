# Checklist mínimo de cierre y entrega (Digital House)

Objetivo: terminar y entregar el Desafío Profesional **rápido, prolijo y sin trabajo de más**.

---

## Paso 1 — Traer los archivos nuevos a tu PC
Hacé `git pull` en tu copia local del repo (o descargá el ZIP desde GitHub en `Code -> Download ZIP`):

```bash
git pull origin main
```

Ya tenés listos en `05_Storytelling/`:
- `Informe_Final_Cambio_Climatico.pdf` (documento final listo para entregar, con 5 gráficos generados desde los CSV limpios y todas las tablas de resultados).
- `Informe_Final_Cambio_Climatico.docx` (versión editable en Word con los mismos gráficos y tablas).
- `Guion_Video_5min.md` (guion exacto para grabar el video leyendo el PDF).

---

## Paso 2 — *(Opcional, recomendado si el evaluador abre notebooks sin correrlos)* Guardar outputs en los notebooks
En el repositorio los `.ipynb` están versionados sin salidas guardadas (y los `.html` viejos están marcados como históricos). Si querés que tus notebooks muestren los gráficos y tablas directamente al abrirlos en Drive/Jupyter:

- **Opción rápida (10 segundos, sin instalar TensorFlow):** actualiza `05_Storytelling/05_informe_final.ipynb` y `04_Redes_Neuronales/04_redes_neuronales_paso4_4_C.ipynb` (+ sus `.html`):
  ```bash
  python scripts/ejecutar_notebooks_entrega.py --solo-rapidos
  ```
- **Opción completa (~3–5 minutos en tu PC o Colab, con `requirements.txt` instalado):** ejecuta en orden Etapa 3, Etapa 4 (4.1 a 4.4.C) y Etapa 5, generando también `datos/intermedios/*.csv` y los `.html` actualizados:
  ```bash
  python scripts/ejecutar_notebooks_entrega.py
  ```

*(Nota: las Etapas 1 y 2 requieren los 5 Excel originales en `datos/originales/`, que intencionalmente no se distribuyen; sus `.html` históricos ya muestran el EDA y la limpieza.)*

---

## Paso 3 — Grabar el video de 5 minutos (una sola toma)
1. Abrí `05_Storytelling/Informe_Final_Cambio_Climatico.pdf` en pantalla completa.
2. Seguí `05_Storytelling/Guion_Video_5min.md` bloque por bloque mientras vas scrolleando por las 8 páginas del PDF.
3. Guardá el archivo como `Video_Presentacion_Cambio_Climatico.mp4` (duración objetivo: **4:30 – 5:00 min**).

---

## Paso 4 — Armar la carpeta de Google Drive
Creá una carpeta en Google Drive llamada por ejemplo `Entrega_Final_Cambio_Climatico_Nelson_Pullella` con esta estructura simple:

```text
Entrega_Final_Cambio_Climatico_Nelson_Pullella/
├── 1_Video/
│   └── Video_Presentacion_Cambio_Climatico.mp4
├── 2_Documento/
│   ├── Informe_Final_Cambio_Climatico.pdf
│   └── Informe_Final_Cambio_Climatico.docx
├── 3_Notebooks/
│   ├── 01_EDA/
│   ├── 02_Limpieza/
│   ├── 03_Modelado_ML/
│   ├── 04_Redes_Neuronales/
│   └── 05_Storytelling/
├── datos/
│   └── limpios/                (los 5 CSV limpios)
├── docs/
│   └── neural-validation.md
├── README.md
└── requirements.txt
```

---

## Paso 5 — Compartir link y enviar
1. Clic derecho sobre la carpeta en Google Drive → **Compartir**.
2. En *Acceso general*, cambiar a **Cualquier persona con el enlace** con rol **Lector** (*Viewer*).
3. Probar el link en una ventana de incógnito del navegador para confirmar que abre sin pedir permiso.
4. Pegar el enlace de Google Drive (y opcionalmente el link del repo `https://github.com/Nelneu/desafio_cambio_climatico`) en la plataforma de Digital House y marcar como entregado.
