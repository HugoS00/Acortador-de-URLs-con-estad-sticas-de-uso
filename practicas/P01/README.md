# Práctica 1 — Modelos de servicio y despliegue (AVANCE PARCIAL)

**Materia:** Sistemas Distribuidos · ESCOM-IPN · Grupo 7CV1  
**Proyecto integrador:** Acortador de URLs con estadísticas de uso  
**Estado:** Avance de las actividades A1, A2 y A3. No representa una entrega completa.

## Objetivo

Explorar las herramientas de administración y facturación de proveedores de nube, conocer el uso de las alertas de presupuesto y comparar costos estimados de infraestructura entre regiones.

## A1. Exploración de consola de AWS

Se exploró la consola de Amazon Web Services, el selector de regiones y el panel de facturación. Se identificó la región **México (Central)** (`mx-central-1`). Las evidencias muestran un panel de créditos con **120 USD de saldo en el momento de la captura** y **0 USD de crédito utilizado**. Estos montos son históricos y deben verificarse otra vez en la consola antes de afirmar que siguen vigentes.

**Evidencias:** archivos con prefijo `P01_A1_AWS_` en `evidencias/P01/`.

## A2. Presupuestos y alertas en AWS

Las evidencias muestran la creación de dos presupuestos identificados como:

- `P1-Hugo-AWS`
- `P1-Hugo-AWS-Cero`

En la captura del listado ambos aparecen en buen estado. **Pendiente:** documentar el detalle de los umbrales, correos de notificación y un nuevo estado de los presupuestos. Las capturas actuales no permiten comprobar todos los porcentajes exigidos por la práctica (50 %, 80 %, 100 % y pronóstico cuando aplique).

**Evidencias:** `P01_A2_AWS_Presupuestos.png`, `P01_A2_AWS_GastoCero.png`.

## A3. Estimaciones con AWS Pricing Calculator

Se realizó una comparación de costos mensuales entre **México (Central)** y **Este de EE. UU. (Norte de Virginia)** para una arquitectura con cómputo EC2, base de datos RDS, almacenamiento S3, balanceador de carga y transferencia de datos.

| Servicio | México (USD/mes) | Estados Unidos (USD/mes) |
|---|---:|---:|
| Amazon EC2 | 34.42 | 32.77 |
| Amazon RDS | 30.16 | 27.12 |
| Amazon S3 | 1.30 | 1.24 |
| Elastic Load Balancing | 18.09 | 17.23 |
| Transferencia de datos | 9.00 | 9.00 |
| **Total mensual** | **92.97** | **87.36** |
| **Total anual, multiplicando por 12** | **1,115.64** | **1,048.32** |

**Diferencia:** 5.61 USD por mes (aproximadamente 6.42 % más en México respecto de Estados Unidos). Los costos son estimaciones mostradas en capturas realizadas anteriormente, no costos facturados ni precios garantizados a la fecha de lectura.

Las capturas muestran la configuración de EC2 con 30 GB de disco SSD gp3; se recomienda conservar y exportar la cotización original de la calculadora para verificar todas las cantidades y supuestos.

**Evidencias:** archivos con prefijo `P01_A3_AWS_` en `evidencias/P01/`.

## Actividades y evidencias aún pendientes

- **Segundo proveedor:** registrar las actividades de A1/A2 en la otra cuenta elegida por el equipo (por ejemplo, Azure) y verificar alertas personales en cada cuenta.
- **A2:** capturas del detalle de umbrales y destinatarios, además de una comprobación posterior.
- **A3:** exportación de cotizaciones; otras dos estimaciones (México y EE. UU.) con el segundo proveedor; estimación preliminar específica del acortador de URLs, y tabla de la rúbrica con cantidades y capa gratuita.
- **B1:** identificación de 14 servicios de dos proveedores, unidades de cobro y disponibilidad en México, más ejemplo SaaS.
- **B2:** cinco capturas de las características esenciales del NIST con explicaciones.
- **B3:** inventario y evidencia de gasto/presupuestos sin recursos indebidos y limpieza de información sensible.
- Completar las tres tablas oficiales, las seis preguntas de análisis, conclusiones, referencias, uso de IA y contribución real de cada integrante.
- Añadir los commits realizados realmente por cada integrante y la bitácora de los días requeridos, si existe registro auténtico de ellos.

## Privacidad y evidencias

Esta copia de las capturas oculta el área superior con el identificador de la cuenta de AWS porque el repositorio será público. Si el docente exige ver el identificador íntegro, compartir las capturas originales solo mediante un canal privado. No subir contraseñas, archivos `.env`, tokens ni llaves a GitHub.

## Uso de IA

Se utilizó ChatGPT como apoyo para clasificar las capturas, estructurar este avance y calcular sumas y diferencias a partir de los valores visibles. Los resultados de ejecución se deben verificar con la evidencia original.
