# Lecture 19: AI Supply Chains

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 19 de 20 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=lPx5PF1ttkc)

## Resumen

Rishi, investigador que coacuñó el término 'foundation models', analiza el impacto económico de la IA. Primero describe las cadenas de suministro de la IA (compute, datos y distribución de modelos) y la estructura de las organizaciones involucradas; luego usa la economía del crecimiento y las general purpose technologies para razonar sobre cómo la IA podría afectar el GDP, la productividad y el trabajo.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** supply chain de la IA, monopolios en semiconductores (ASML, TSMC, NVIDIA), web crawling y robots.txt, precio de los datos y licencias, modelos abiertos vs cerrados, general purpose technology, complementary innovations, J-curve de productividad, GDP y consumer surplus (GDP-B), Baumol's cost disease, función de producción (capital, labor, TFP), ideas como bien non-rival

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lPx5PF1ttkc) | **Introducción y presentación del orador** | Percy retoma el impacto social de la IA, la mirada hacia afuera del 'box', y presenta a Rishi y su trabajo en economía de la IA. |
| [02:07](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=127s) | **Preguntas centrales de la economía de la IA** | Se plantean preguntas a nivel macro (peso de las empresas de IA en el S&P 500), a nivel de empleo (caída del hiring junior de software) y entre trabajadores (call center). |
| [06:56](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=416s) | **Por qué importan las organizaciones y no solo la tecnología** | Aunque los modelos de Google, Anthropic y OpenAI rindan parecido, sus decisiones de lanzamiento, precios e integración vertical generan impactos económicos distintos. |
| [12:07](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=727s) | **La supply chain de la IA: visión general** | Se presenta el esquema de datos y compute que alimentan modelos y aplicaciones, mirando a la vez los activos técnicos y las empresas que los proveen. |
| [13:39](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=819s) | **Compute: semiconductores y chips** | ASML, TSMC y NVIDIA ocupan cuellos de botella casi monopólicos en la cadena, con implicancias de resiliencia y geopolítica (export controls, Taiwán). |
| [19:00](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=1140s) | **Clouds y data centers** | Amazon, Microsoft y Google dominan el training, el mercado de inferencia es más heterogéneo, y los data centers requieren también tierra, electricidad y agua. |
| [20:29](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=1229s) | **Fuentes de datos y mecanismos de adquisición** | Se distingue data producida por la firma, data de usuarios, data pública crawleable y data comprada o licenciada, con mucha menos concentración que en compute. |
| [24:10](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=1450s) | **Web crawling y restricciones de robots.txt** | Cada vez más sitios restringen el crawling, y las restricciones afectan de forma asimétrica a distintos crawlers de empresas de IA. |
| [26:15](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=1575s) | **Precios de datos y su relación con la ley** | Cada vía de adquisición tiene su propio esquema de costos; el settlement de Anthropic por copyright (1.5 mil millones por ~500.000 obras) revela un precio implícito de unos $3.000 por obra. |
| [28:54](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=1734s) | **Por qué importa la cadena de datos** | Sirve para estimar disponibilidad de datos, cumplir leyes (copyright, privacidad, GDPR, CSAM) y entender efectos de competencia por acceso exclusivo. |
| [30:59](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=1859s) | **Distribución de modelos: cerrado vs abierto** | Desde no distribuir el modelo hasta liberar weights, datos y código; esta decisión afecta control vertical, precios, privacidad y posibilidad de fine-tuning y distillation. |
| [36:47](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=2207s) | **Hacia dónde vamos: lecturas y advertencias** | Se recomiendan lecturas sobre IA y mercado laboral y se aclara que la mirada de growth es macro y se limita a LLMs y frontier AI. |
| [40:28](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=2428s) | **Pronósticos sobre el impacto de la IA** | Se contrastan predicciones desde Acemoglu (modesto), 'AI as a Normal Technology', Dario Amodei y visiones extremas de utopía o riesgo existencial. |
| [45:08](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=2708s) | **IA como general purpose technology** | Se evalúan los tres criterios de Bresnahan y Trajtenberg (pervasiveness, mejora en el tiempo, complementary innovations) y se explica la J-curve de productividad. |
| [51:59](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=3119s) | **Crecimiento del GDP y la paradoja de Solow** | El GDP crece de forma muy predecible al 2% anual, y las tecnologías gratuitas de la era internet no aparecen en las estadísticas de productividad. |
| [55:11](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=3311s) | **Alternativas al GDP: GDP-B y consumer surplus** | Midiendo willingness to pay se estima un consumer surplus de la IA generativa de unos $100 mil millones al año en EE.UU., que el GDP tradicional no captura. |
| [57:52](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=3472s) | **Un solo sector productivo y Baumol's cost disease** | Si la IA mejora mucho un solo sector, el impacto en GDP es mucho menor que la ganancia de productividad, y los demás sectores se encarecen. |
| [1:02:05](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=3725s) | **IA como nueva fuente de labor** | Con la función de producción de capital, labor y TFP, el GDP crece mucho solo si el capital crece al mismo ritmo que la labor aportada por la IA. |
| [1:05:51](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=3951s) | **IA como generadora de ideas** | Siguiendo a Romer, las ideas son non-rival, por lo que una IA que produce ideas en R&D podría generar crecimiento más rápido que exponencial. |
| [1:08:29](https://www.youtube.com/watch?v=lPx5PF1ttkc&t=4109s) | **Preguntas y respuestas** | Rishi da su visión personal (tecnología del siglo), habla de limitaciones de recursos como la energía, y discute la J-curve y los factores organizacionales que retrasan la productividad. |
