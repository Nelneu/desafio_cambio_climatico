# Guion para el video explicativo (5 minutos)

> **Objetivo:** grabar el video en **una sola toma** (duración objetivo: **4:40 – 4:55 min**), compartiendo pantalla con [`Informe_Final_Cambio_Climatico.pdf`](./Informe_Final_Cambio_Climatico.pdf) abierto en pantalla completa. No necesitás editar ni usar diapositivas aparte: el propio PDF ya tiene todos los gráficos ordenados para ir scrolleando.

---

## Preparación rápida (2 minutos antes de grabar)

1. Abrí `Informe_Final_Cambio_Climatico.pdf` en Chrome/Edge o visor PDF (vista página completa o ajuste al ancho).
2. Abrí también el repositorio en otra pestaña solo si querés mostrar la estructura de carpetas al final (opcional).
3. Herramienta más rápida en Windows: **Loom** (gratis, te da descarga MP4), **Clipchamp** (viene en Windows 11), **Zoom** (reunión solo vos + grabar) o **OBS Studio**.
4. Hablá a ritmo natural (~130 palabras por minuto). Si te trabás una palabra, seguí de largo sin cortar: en entregas académicas importa la claridad y el rigor, no la locución perfecta.

---

## Guion minuto a minuto

### Bloque 1 — Apertura y objetivo (`0:00 – 0:35`)
**Qué mostrar en pantalla:** Página 1 del PDF (Portada + tarjetas KPI + Resumen ejecutivo).

> «Hola, soy Nelson Pullella y presento mi Desafío Profesional de Data Science de Digital House: **Cambio Climático y Energías Renovables en Argentina**.
>
> El proyecto recorre las cinco etapas completas —análisis exploratorio, limpieza ETL, Machine Learning clásico, Redes Neuronales y Storytelling— sobre una muestra de 16 países entre 1990 y 2018 y series mensuales de generación renovable de Argentina.
>
> Todo el trabajo gira alrededor de cuatro preguntas: cómo evolucionaron las emisiones de CO₂, qué explica las emisiones per cápita, qué pasó con las renovables en Argentina y cómo se ubica el país en el mapa global.»

---

### Bloque 2 — Datos y P1: Evolución de CO₂ (`0:35 – 1:25`)
**Qué mostrar en pantalla:** **Página 2** (tabla de 5 CSV) y pasar a **Página 3 — Figura 1** (Evolución de CO₂ 1990–2018).

> «En la etapa de limpieza integramos cinco archivos Excel heterogéneos —con distintas unidades y formatos— en cinco datasets limpios y reproducibles.
>
> Mirando la **Figura 1**, en la muestra de 16 países las emisiones casi se duplicaron entre 1990 y 2018, con una aceleración muy marcada entre 2000 y 2014 liderada por China e India, y una desaceleración reciente donde países como Reino Unido y Portugal lograron crecer bajando emisiones.
>
> En el panel derecho vemos el caso de **Argentina**: las emisiones totales subieron 83% en 28 años —de 101 a 185 millones de toneladas—, pero las emisiones **per cápita** se mantuvieron moderadas y relativamente estables, pasando de 3,1 a 4,2 toneladas por habitante.»

---

### Bloque 3 — P2: El hallazgo central y ML vs. Deep Learning en regresión (`1:25 – 2:25`)
**Qué mostrar en pantalla:** **Página 4 (mitad superior) — Figura 2** (Scatter energía per cápita vs. CO₂ per cápita + barras de R²).

> «La pregunta más fuerte del proyecto fue qué explica esas emisiones per cápita. En la **Figura 2** se ve el hallazgo central: una correlación de **0,99** entre consumo de energía per cápita y emisiones de CO₂ per cápita en nuestra muestra de 461 observaciones.
>
> Cuando modelamos esto —cuidando ajustar el escalador estrictamente solo sobre entrenamiento para evitar fuga de datos— los modelos lineales con las variables base (OLS, Ridge y Lasso) llegaron a un R² cercano a **0,76** en la comparativa 4.4.A, mientras que una red neuronal **MLP** alcanzó **0,926 ± 0,010** promediando tres semillas (y 0,98 en el protocolo separado 4.1).
>
> Ahora bien, un aprendizaje clave fue que al incorporar manualmente la variable derivada `energía / población`, un modelo lineal también logra un ajuste muy alto en esa partición. Y siempre aclaramos el límite metodológico: esto muestra una asociación fuerte en esta muestra con split por filas, no demuestra causalidad ni generalización automática a países inéditos.»

---

### Bloque 4 — P3: El boom RenovAr, la brecha definicional y Forecasting LSTM (`2:25 – 3:30`)
**Qué mostrar en pantalla:** **Página 4 (mitad inferior) — Figura 3** (Serie mensual 2011–2018 + Brecha 30,7% vs. 2,5% + MAPE 2018).

> «Pasando a renovables en Argentina, en la **Figura 3** vemos los 96 meses de generación renovable moderna bajo la **Ley 27.191**, que excluye grandes represas hidroeléctricas. Entre 2011 y 2017 el crecimiento fue gradual hasta el 2% de la demanda, pero en **2018** hay un salto abrupto por la entrada de parques eólicos y solares del programa **RenovAr**, llegando al 2,5% en 2018 y duplicándose al 5,1% en 2019.
>
> Acá aparece una distinción crítica de política pública: los reportes internacionales muestran a Argentina con **30,7%** de renovables porque suman represas históricas como Yacyretá o El Chocón, mientras que en renovables modernas recién estábamos en **2,5%**.
>
> Para pronosticar los 12 meses de 2018 comparamos **ARIMA** contra redes **LSTM**, corrigiendo el protocolo para elegir hiperparámetros solo con validación en 2017 y evaluar 2018 una sola vez. La LSTM ajustada logró un **MAPE de 20,43% ± 0,10%**, frente a 20,74% de la LSTM simple y 26,68% de ARIMA. Eso sí: con solo 96 meses y un quiebre regulatorio fuerte en 2018, ningún modelo pudo anticipar el boom RenovAr, y la diferencia no prueba superioridad estadística.»

---

### Bloque 5 — P4 y Síntesis ML vs. DL (`3:30 – 4:25`)
**Qué mostrar en pantalla:** **Página 5 — Figura 4** (Mapa global 2018) y bajar a **Página 6 — Tabla 1** (7 modelos + aprendizajes).

> «En el mapa global de 2018 (**Figura 4**), Argentina queda en una **zona intermedia o de inercia**: emisiones per cápita moderadas (4,2 t, debajo de la mediana), 30,7% de renovables globales dominadas por hidro grande y PBI per cápita medio. Por eso el benchmarking justo es compararla con países como Chile o Portugal, no con Estados Unidos o Australia.
>
> En la **Tabla 1** comparamos todos los modelos en métrica, tiempo, cantidad de parámetros, variabilidad entre semillas e interpretabilidad. La gran lección técnica del proyecto es que **Deep Learning no gana por defecto**: en datasets chicos siempre hay que reportar varias semillas —en una corrida alternativa de LSTM el MAPE varió casi 7 puntos entre semillas— y en política pública muchas veces conviene un modelo lineal de 7 coeficientes auditables antes que una caja negra de 10.000 parámetros.»

---

### Bloque 6 — Cierre, recomendaciones y limitaciones (`4:25 – 4:55`)
**Qué mostrar en pantalla:** **Página 7 — Figura 5** (El viaje en 4 etapas + 5 recomendaciones) y opcionalmente **Página 8** (Apéndice).

> «Para cerrar, nos quedamos con tres recomendaciones concretas: primero, separar siempre hidroeléctrica grande de renovables modernas en reportes públicos; segundo, usar comparables regionales adecuados para evaluar la transición; y tercero, combinar rigor de validación —sin data leakage, con múltiples semillas y honestidad sobre las limitaciones de muestra— con modelos acordes al nivel de auditabilidad requerido.
>
> Todo el código, los notebooks, los datasets limpios y la documentación técnica están organizados en el repositorio y en la carpeta de entrega. Muchas gracias.»

---

## Chequeo final antes de subir el video
- [ ] Duración total entre **4:30 y 5:15 minutos** (idealmente ≤ 5:00).
- [ ] Audio claro y legible.
- [ ] Archivo exportado en `.mp4` (ej. `Video_Presentacion_Cambio_Climatico_Nelson_Pullella.mp4`).
