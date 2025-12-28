# Dinámicas emergentes de difusión cultural en un modelo espacial de Axelrod

Este repositorio acompaña al trabajo **“Dinámica temporal y espacial de la diversidad cultural en un modelo de Axelrod”**.

El objetivo del estudio es analizar cómo **patrones colectivos macroscópicos**, como el **consenso cultural global** o la **fragmentación cultural persistente**, pueden emerger a partir de **interacciones locales entre agentes** culturalmente caracterizados, siguiendo el **modelo de difusión cultural propuesto por Axelrod**, en un espacio bidimensional con agentes estáticos.

---

## Documento principal

El artículo completo del trabajo se encuentra en:

* `paper/axelrod_static_model.pdf`

En él se describen:

* El contexto teórico y el estado del arte del modelo de Axelrod.
* La definición formal del modelo cultural y las reglas de interacción.
* La configuración experimental y metodología de simulación.
* El análisis de los resultados temporales y espaciales.
* La discusión y conclusiones.

---

## Estructura del repositorio

```text
AXELROD_STATIC_MODEL
├── data/
│   ├── cultural_diversity_f5_q10.csv
│   └── cultural_diversity_f10_q20.csv
│
├── models/
│   └── axelrod_static_model.nlogox
│
├── paper/
│   └── axelrod_static_model.pdf
│
├── results/
│   ├── plots/
│   │   ├── diversity_f5_q10.png
│   │   └── diversity_f10_q20.png
│   │
│   └── snapshots/
│       ├── A_t0.png
│       ├── A_tmid.png
│       ├── A_tfinal.png
│       ├── B_t0.png
│       ├── B_tmid.png
│       └── B_tfinal.png
│
├── src/
│   └── plot_cultural_diversity.py
│
└── README.md
```

---

## Descripción del modelo

El modelo implementa una **versión espacial bidimensional del modelo cultural de Axelrod** mediante simulación basada en agentes en la plataforma **NetLogo**.

Cada agente:

* Ocupa una posición fija en una red cuadrada bidimensional.
* Está caracterizado por un **vector cultural discreto** compuesto por:

  * un número de rasgos culturales (F),
  * cada uno con (q) valores posibles.

### Mecanismos fundamentales

Los principales mecanismos del modelo son:

* **Homofilia cultural**
  La probabilidad de interacción entre dos agentes es proporcional a su similitud cultural, definida como la fracción de rasgos compartidos.

* **Influencia social**
  Cuando dos agentes interactúan, uno de ellos adopta el valor de un rasgo cultural en el que difieren, aumentando su similitud.

* **Interacción local**
  Las interacciones se producen únicamente entre vecinos dentro de un radio espacial fijo.

El tiempo evoluciona en pasos discretos (*ticks*) siguiendo un esquema de **actualización asíncrona**.

---

## Modelo NetLogo

* `models/axelrod_static_model.nlogox`
  Archivo de NetLogo que implementa el modelo cultural de Axelrod con agentes estáticos, incluyendo la interfaz de control de parámetros:

  * Número de rasgos culturales (\texttt{features})
  * Número de valores posibles por rasgo (\texttt{traits})
  * Radio de interacción (\texttt{interaction-radius})

El modelo incluye además la medición en tiempo real de la **diversidad cultural global**.

---

## Datos

El directorio `data/` contiene los archivos CSV exportados desde NetLogo con métricas agregadas del sistema:

* `cultural_diversity_f5_q10.csv`
* `cultural_diversity_f10_q20.csv`

Cada archivo recoge la **evolución temporal del número de culturas distintas** presentes en la población para diferentes configuraciones de complejidad cultural.

---

## Resultados

### Gráficas agregadas

* `results/plots/`
  Curvas de la diversidad cultural en función del tiempo:

  * `diversity_f5_q10.png`: régimen de baja complejidad cultural, caracterizado por convergencia hacia el consenso.
  * `diversity_f10_q20.png`: régimen de alta complejidad cultural, caracterizado por fragmentación persistente.

### Estados espaciales

* `results/snapshots/`
  Capturas del estado espacial del sistema en distintos momentos de la simulación:

  * Estado inicial.
  * Estado intermedio.
  * Estado final.

Estas imágenes ilustran la formación de **dominios culturales** y la emergencia de **fronteras culturales estables**.

---

## Análisis y visualización

El script `src/plot_cultural_diversity.py` procesa los archivos CSV generados por NetLogo y reproduce las gráficas de diversidad cultural incluidas en el directorio `results/plots/`.

### Requisitos

* Python 3.x
* matplotlib
* csv (librería estándar)

---

## Reproducibilidad

1. Abrir el modelo en NetLogo mediante `models/axelrod_static_model.nlogox`.
2. Seleccionar los valores de (F), (q) y el radio de interacción.
3. Ejecutar la simulación.
4. Exportar la diversidad cultural en formato CSV al directorio `data/`.
5. Ejecutar `src/plot_cultural_diversity.py` para generar las figuras agregadas.

---

## Autora

**Paula Rosa Rodríguez Morales**
