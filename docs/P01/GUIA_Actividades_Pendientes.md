# Guía práctica para completar la Práctica 1 tú solo

**Objetivo:** aprovechar el README y las 15 capturas anteriores; producir solo las evidencias faltantes. Esta guía es un **plan**, no una certificación de que el trabajo ya se hizo.

## Antes de entrar a las nubes

1. Entra a tu cuenta personal de AWS; revisa que no haya recursos olvidados (pueden cobrar). No crees recursos facturables para tomar capturas.
2. En GitHub, conserva la estructura `practicas/P01/README.md`, `evidencias/P01/`, `bitacora/`.
3. Abre los recursos oficiales de la guía: https://calculator.aws/ y https://azure.microsoft.com/pricing/calculator/.
4. No compartas públicamente contraseñas, tokens, claves de acceso o datos financieros. Las copias del paquete tienen el identificador de cuenta AWS oculto.

## Prioridad 1 — Verificar A2, porque el profesor exige presupuestos

En **AWS → Billing and Cost Management → Budgets**:

- Revisa el presupuesto `P1-Hugo-AWS` (5 USD). Comprueba umbrales reales del 50 %, 80 % y 100 % y 100 % de pronóstico si procede, junto con el correo destinatario.
- Revisa `P1-Hugo-AWS-Cero`. Las capturas antiguas muestran **1.00 USD** en el listado; no basta con el nombre. Comprueba el aviso de gasto cero al superar 0.01 USD exigido por tu guía. Ajusta o crea el presupuesto correcto si es necesario, con cuidado de no borrar pruebas anteriores.
- En preferencias de facturación, verifica avisos de Free Tier; guarda pantallas de lista y detalles (incluidos montos, umbrales y destinatarios).
- Haz una captura nueva de la pantalla de resumen con fecha, para distinguir el estado actual del histórico.
- Repite los presupuestos en el **segundo proveedor** que realmente vayas a utilizar. La práctica exige que sean individuales en cada cuenta.

Nombres sugeridos: `P01_A2_AWS_Umbrales_HugoS00.png`, `P01_A2_AWS_Cero_Detalle_HugoS00.png`, `P01_A2_Azure_Presupuesto_HugoS00.png`.

## Prioridad 2 — Completar A3 con un segundo proveedor

En la **calculadora oficial de Azure**, estima el escenario **equivalente** al de la guía y cotízalo en **Mexico Central** y **East US**:

- Máquina virtual Linux con 2 vCPU, aprox. 4 GiB RAM, 730 h/mes y disco SSD 30 GB.
- Base de datos relacional gestionada pequeña, 20 GB de datos.
- 50 GB de objetos y 100 000 solicitudes mensuales.
- Balanceador de aplicación.
- Salida a internet 100 GB/mes.

Guarda una exportación, enlace o captura de cada región. Si el catálogo no tiene un componente idéntico, anota qué producto de Azure escogiste y por qué. **No copies los números de AWS como si fueran de Azure**.

Después realiza una **quinta estimación**, específica del acortador de URLs, usando los recursos mínimos que propongas. No es preciso aprovisionarlos para cotizar.

Nombres sugeridos: `P01_A3_Azure_Mexico.png`, `P01_A3_Azure_EEUU.png`, `P01_A3_AWS_Proyecto_Acortador.png`.

## Prioridad 3 — Obtener B2 con cinco capturas de AWS

Esta es una de las partes que puedes hacer sin desplegar recursos:

| Característica NIST | Captura |
|---|---|
| Autoservicio bajo demanda | Pantalla EC2 → Launch instance, **sin hacer clic en Launch** |
| Amplio acceso a la red | AWS CloudShell o consola accesible en el navegador |
| Agrupación de recursos | Región `mx-central-1` y zonas de disponibilidad |
| Elasticidad rápida | Menú de tamaños de EC2 o Auto Scaling, **sin crear recursos** |
| Servicio medido | Facturación actual en Cost Explorer/Budgets |

Nombres sugeridos: `P01_B2_NIST_01_HugoS00.png` a `P01_B2_NIST_05_HugoS00.png`.

## Prioridad 4 — B1: completar 14 capturas y una de SaaS

La tabla explicativa de 14 servicios AWS/Azure **ya está escrita** en `practicas/P01/README.md`. Tu trabajo pendiente consiste en consultar las páginas de consola/precios de cada uno: EC2, Elastic Beanstalk, Lambda, EKS, RDS, S3 y Bedrock; Azure Virtual Machines, App Service, Functions, AKS, Azure SQL, Blob Storage y Azure AI Foundry. Para cada producto guarda una captura que indique unidad de cobro, elegibilidad gratuita y disponibilidad en México (o que no está disponible). No crees los recursos para obtener las pantallas.

Toma además una captura de los precios de un SaaS, por ejemplo GitHub (plan por usuario y mes).

## Prioridad 5 — B3: seguridad, gastos y recursos activos

- En AWS revisa **Resource Explorer o Tag Editor** y captura el inventario por todas las regiones; si existe algo, documéntalo, no declares cero sin comprobarlo.
- Abre **Billing → Bills/Cost Explorer** y registra gasto actual, fecha y créditos.
- Abre **Budgets** y captura el estado actual; haz lo mismo en tu segundo proveedor.
- Asegúrate de no tener activos recursos facturables innecesarios; no los borres sin comprobar dependencia o backups.
- Revisa si tu repositorio público contiene datos personales, llaves o contraseñas. Rotar cualquier clave comprometida es más importante que borrar el archivo.

## Cómo subir esta versión a GitHub

1. Descarga y descomprime el ZIP completo de este paquete.
2. Abre el repositorio correspondiente a las prácticas, en la **raíz** de su rama principal.
3. Selecciona `practicas`, `evidencias`, `bitacora` (y, si lo deseas, `docs`) y súbelas a través de **Agregar archivo → Cargar archivos**. La carpeta del paquete no debe quedar anidada dentro del repositorio.
4. Si GitHub indica que `practicas/P01/README.md` ya existe, debe actualizarse el archivo anterior con este contenido; evita crear `practicas/practicas/P01` por error. Comprueba la vista previa de los cambios.
5. Mensaje de commit recomendado: `P01: se amplía reporte individual con análisis y evidencias AWS`.
6. Después de confirmar, abre `practicas/P01/README.md` y haz clic en algunos enlaces de las capturas para verificar que funcionan.

## Importante sobre la calificación

La convocatoria entregada por el profesor solicita trabajo de equipo con **commits de cada integrante** y presupuestos individuales. Aunque tú prepares el reporte completo, eso no crea evidencia de trabajo de otras cuentas o personas. Si tu profesor exige autoría de todos, consúltalo con él; no atribuyas artificialmente aportaciones. La fecha ordinaria y el margen tardío ya pasaron, por lo que la aceptación actual depende del docente.
