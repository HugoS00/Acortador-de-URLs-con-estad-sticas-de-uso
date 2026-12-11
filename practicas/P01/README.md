# Práctica 1 — Modelos de servicio y despliegue

**Exploración de consolas, calculadoras de costos y alertas de presupuesto**  
**Institución:** Instituto Politécnico Nacional — Escuela Superior de Cómputo (ESCOM)  
**Carrera:** Ingeniería en Sistemas Computacionales, Plan 2020  
**Asignatura / grupo:** Sistemas Distribuidos / 7CV1  
**Profesor:** MBA. Rodrigo Ojeda Santillán  
**Integrantes del equipo:** Hugo Santos Garduño; Peña Reyes Oscar Yishaq; Ángel Pérez Alejandro  
**Responsable del avance documentado:** Hugo Santos Garduño (cuenta de GitHub: `HugoS00`)  
**Proyecto integrador vinculado:** Acortador de URLs con estadísticas de uso  
**Última actualización del reporte:** 11 de diciembre de 2026  
**Estado:** reporte ampliado; **evidencias de AWS parciales; otras actividades pendientes de verificación real**.

> **Alcance y transparencia.** Este informe utiliza las capturas de AWS que se conservaron del trabajo realizado anteriormente. Las cantidades de costos y créditos corresponden al momento de esas capturas; no prueban que los valores sigan vigentes. Se añaden explicaciones teóricas y respuestas de análisis, claramente diferenciadas de configuraciones verificadas. No se afirma que se hayan completado tareas en Azure ni que existan evidencias que no están anexadas. La práctica original exige dos proveedores y alertas individuales en todas las cuentas usadas.

## 1. Introducción y objetivo

El cómputo en la nube permite utilizar infraestructura y servicios de tecnología mediante internet sin comprar ni mantener físicamente cada servidor. Su uso tiene ventajas como la flexibilidad y la posibilidad de escalar recursos, pero también implica controlar gastos, seleccionar regiones y comprender qué administra el proveedor y qué queda a cargo del usuario.

El objetivo de esta práctica es reconocer las consolas y los modelos de servicio en la nube, configurar presupuestos con alertas, comparar estimaciones económicas y relacionar las cinco características esenciales del cómputo en la nube con funciones reales de los proveedores. Para el proyecto del acortador de URLs, estas actividades ayudarán a justificar la elección de proveedor y a construir una primera arquitectura viable.

## 2. Actividad A1. Exploración de la consola, cuenta y facturación

Se ingresó a la consola de **Amazon Web Services (AWS)**, se revisó el panel principal, el selector de regiones y las secciones de costos y créditos. Se identificó la región **México (Central), `mx-central-1`** y se observó la alternativa de Estados Unidos para la comparación económica.

| Proveedor | Unidad de facturación | Región en México | Créditos observados en la captura | Fecha de vencimiento observada | Estado |
|---|---|---|---|---|---|
| AWS | Cuenta de AWS | México (Central), `mx-central-1` | 120.00 USD disponibles; 0.00 USD utilizados | 26/10/2027 para los créditos mostrados | Exploración documentada con capturas |
| Azure (segundo proveedor propuesto) | Suscripción | Mexico Central (`mexicocentral`) | **Pendiente de consultar** | **Pendiente de consultar** | No hay evidencias en el ZIP |

El identificador completo de cuenta de AWS se omitió de las copias públicas de las capturas. Puede consultarse en la consola autenticada y, si el docente lo requiere, verificarse en privado. Una captura que indique 0 USD utilizados en créditos **no equivale necesariamente a una factura actual de 0 USD**: debe consultarse además Billing → Bills o Cost Explorer.

**Evidencias de AWS:** [consola](../../evidencias/P01/P01_A1_AWS_01.png) · [regiones](../../evidencias/P01/P01_A1_AWS_02.png) · [costos](../../evidencias/P01/P01_A1_AWS_03.png) · [créditos](../../evidencias/P01/P01_A1_AWS_Creditos.png) · [detalle](../../evidencias/P01/P01_A1_AWS_CreditosDetalle.png) · [vencimiento](../../evidencias/P01/P01_A1_AWS_VencimientoCreditos.png).

**Por completar en la consola:** la información de una segunda nube, el saldo y fecha de vencimiento actuales, una captura de facturación actual que sea verificable y el identificador de cuenta para el reporte privado.

## 3. Actividad A2. Presupuestos y alertas de gasto

En AWS se documentó la creación de los presupuestos `P1-Hugo-AWS` y `P1-Hugo-AWS-Cero`. Las capturas del listado los muestran en buen estado en el momento de la toma.

| Presupuesto AWS | Monto que se alcanza a ver | Evidencia | ¿Qué falta verificar? |
|---|---:|---|---|
| `P1-Hugo-AWS` | 5.00 USD mensuales | Listado de presupuestos | Umbrales 50 %, 80 % y 100 % del gasto real; pronóstico; correo destinatario; estado actual |
| `P1-Hugo-AWS-Cero` | La captura del listado muestra 1.00 USD | Mensaje de creación y listado | Revisar si se configuró la alerta efectiva de gasto cero al superar 0.01 USD; no darlo por hecho solo por el nombre |
| Presupuesto de segundo proveedor | Pendiente | No anexada | Crear y capturar presupuesto y alertas según la plataforma elegida |

La práctica del profesor pide un presupuesto mensual de **5 USD**, avisos de **50 %, 80 % y 100 %** del gasto real y **100 % del pronóstico** cuando exista. Para AWS pide adicionalmente la advertencia de gasto cero y alertas de uso de la capa gratuita. Esta tabla documenta lo visible, **no confirma** que todos los umbrales estén activos.

**Evidencias de AWS:** [presupuestos](../../evidencias/P01/P01_A2_AWS_Presupuestos.png) · [gasto cero](../../evidencias/P01/P01_A2_AWS_GastoCero.png).

**Comprobación pendiente para finalizar A2:** entrar en Billing and Cost Management → Budgets; abrir cada presupuesto, registrar monto, tipo, periodo, correo y todos los umbrales; capturar el detalle; comprobar alertas de Free Tier; repetir en la segunda cuenta. Las capturas históricas no sustituyen la verificación de funcionamiento hoy.

## 4. Actividad A3. Calculadoras de costos

### 4.1 Arquitectura de referencia

La práctica solicita simular una arquitectura con una máquina virtual Linux de 2 vCPU y 4 GB RAM (730 horas por mes), disco SSD de 30 GB, una base de datos relacional gestionada de tamaño pequeño con 20 GB, 50 GB de almacenamiento de objetos con 100 000 solicitudes al mes, un balanceador de aplicación y 100 GB de tráfico de salida. Esos son los **supuestos solicitados por la guía**; no todos los detalles de cada recurso pueden verificarse en las capturas conservadas.

En AWS Pricing Calculator se cotizaron EC2, RDS, S3, Elastic Load Balancing y transferencia de datos en México y Estados Unidos. Estos son los importes **visibles en las capturas**, en dólares estadounidenses:

| Recurso | Unidad de cobro principal | México (USD/mes) | EE. UU. (USD/mes) | Diferencia (USD/mes) | Capa gratuita/bonificaciones |
|---|---|---:|---:|---:|---|
| EC2 (Linux) | Horas de instancia + almacenamiento EBS | 34.42 | 32.77 | 1.65 | Depende de plan, tipo y créditos; no se presume gratuito |
| RDS | Horas de instancia + GB de almacenamiento | 30.16 | 27.12 | 3.04 | Depende de plan/uso; no se presume gratuito |
| S3 | GB-mes + solicitudes | 1.30 | 1.24 | 0.06 | Franquicias y créditos según condiciones vigentes |
| Elastic Load Balancing | Horas de balanceador + capacidad procesada | 18.09 | 17.23 | 0.86 | Franquicias y créditos según condiciones vigentes |
| Transferencia de datos | GB de salida | 9.00 | 9.00 | 0.00 | Depende de los límites gratuitos correspondientes |
| **TOTAL MENSUAL** | | **92.97** | **87.36** | **5.61** | No son cargos reales de la cuenta |
| **TOTAL ANUAL (× 12)** | | **1,115.64** | **1,048.32** | **67.32** | Proyección simple, no descuento aplicado |

**Cálculos:**

- Total México = 34.42 + 30.16 + 1.30 + 18.09 + 9.00 = **92.97 USD/mes**.
- Total Estados Unidos = 32.77 + 27.12 + 1.24 + 17.23 + 9.00 = **87.36 USD/mes**.
- Diferencia absoluta = 92.97 − 87.36 = **5.61 USD/mes**.
- Diferencia porcentual tomando a EE. UU. como base = (5.61 ÷ 87.36) × 100 = **6.42 %**.
- El componente con mayor diferencia individual fue **RDS (3.04 USD/mes)**.

Estos importes son históricos: provienen de las estimaciones capturadas y **no deben presentarse como cotización válida o saldo actual**. Se recomienda exportar la configuración original y guardar su enlace para que el profesor pueda reproducir los supuestos.

**Evidencias AWS:** [EC2 y disco](../../evidencias/P01/P01_A3_AWS_EC2_Almacenamiento.png) · [EC2 México](../../evidencias/P01/P01_A3_AWS_EC2_Mexico.png) · [EC2 + RDS](../../evidencias/P01/P01_A3_AWS_EC2_RDS_Mexico.png) · [EC2 + RDS + S3](../../evidencias/P01/P01_A3_AWS_EC2_RDS_S3_Mexico.png) · [con balanceador](../../evidencias/P01/P01_A3_AWS_EC2_RDS_S3_ALB_Mexico.png) · [total México](../../evidencias/P01/P01_A3_AWS_Mexico_Completo.png) · [total EE. UU.](../../evidencias/P01/P01_A3_AWS_EstadosUnidos_Completo.png).

### 4.2 Cuatro estimaciones exigidas por la práctica

| Comparación solicitada | Costo mensual | Estado |
|---|---:|---|
| AWS — México | 92.97 USD | Captura disponible |
| AWS — Estados Unidos | 87.36 USD | Captura disponible |
| Azure — México | **Pendiente** | Falta cotización oficial |
| Azure — Estados Unidos | **Pendiente** | Falta cotización oficial |

Para completar esta parte, repetir los mismos recursos y cantidades en la [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/), escoger Mexico Central y East US y guardar las dos cotizaciones con evidencia. No es válido fabricar cifras o inferir el precio de Azure a partir del de AWS.

### 4.3 Primera estimación del proyecto integrador: acortador de URLs

Para empezar, la aplicación requiere un backend que genere y resuelva enlaces, una base de datos donde se almacenen código y URL, y un registro de visitas. La arquitectura de referencia de AWS podría servir como **escenario de capacidad superior**, pero no debe confundirse con una cotización específica del proyecto, porque todavía no se ha calculado su carga ni se han seleccionado instancias definitivas.

| Componente del acortador | Alternativa preliminar | Modelo | Qué falta medir/cotizar |
|---|---|---|---|
| API de enlaces | FastAPI en EC2 o servicio gestionado | IaaS o PaaS | CPU, memoria, horas y número de solicitudes |
| Persistencia | PostgreSQL mediante RDS | Base de datos gestionada | Tipo de instancia y almacenamiento |
| Estadísticas | Endpoints sobre la misma API inicialmente | Aplicación web | Número de visitas y almacenamiento |
| Balanceo | ALB cuando exista más de una instancia | Servicio gestionado | Horas y capacidad utilizadas |
| Evidencias y objetos | S3, si hace falta | Almacenamiento de objetos | GB almacenados y solicitudes |

**Decisión preliminar:** empezar por una configuración reducida que permita pruebas y evolucionar después a contenedores y Kubernetes para el proyecto integrador. El presupuesto dependerá del proveedor y recursos escogidos. **No se ha probado todavía ningún despliegue.**

## 5. Actividad B1. Identificación de modelos de servicio

La siguiente tabla es una **comparación documental** de servicios de AWS y Azure. Su función es dejar preparado el reporte teórico; la práctica pide además entrar a las consolas, registrar la unidad de cobro exacta, la disponibilidad en México y realizar **14 capturas** (siete por proveedor). Sin esas capturas, la actividad B1 continúa pendiente de verificación.

| Proveedor | Servicio | Modelo | Qué administra el proveedor | Qué administra el usuario | Unidad principal de cobro | ¿Gratis? / ¿En México? |
|---|---|---|---|---|---|---|
| AWS | EC2 | IaaS | Centro de datos, hardware y virtualización | Sistema operativo, aplicaciones, datos y configuración | Instancia-hora + GB-mes de EBS | Revisar beneficios de cuenta; EC2 cotizado en México |
| AWS | Elastic Beanstalk | PaaS | Orquestación del entorno y componentes administrados | Código, aplicación y parámetros | Recursos subyacentes (EC2, ALB, etc.) | Verificar costo y región |
| AWS | Lambda | FaaS / serverless | Ejecución del código e infraestructura | Función, permisos y datos | Invocaciones y duración | Verificar cuota y región |
| AWS | EKS | Contenedores gestionados | Plano de control del orquestador | Imágenes, manifiestos y nodos según modalidad | Cluster-hora y recursos | Verificar modalidad y región |
| AWS | RDS | Base de datos gestionada | Motor administrado, parches y respaldos según configuración | Esquema, consultas, accesos y datos | Instancia-hora + GB-mes | RDS cotizado en México; gratuidad por verificar |
| AWS | S3 | Almacenamiento de objetos | Infraestructura y durabilidad del servicio | Buckets, objetos y políticas | GB-mes, solicitudes y transferencia | S3 cotizado en México; cuota por verificar |
| AWS | Bedrock | IA gestionada | Servicio de acceso a modelos | Prompts, datos y aplicación | Tokens, peticiones o capacidad | Verificar modelo y región |
| Azure | Virtual Machines | IaaS | Hardware y virtualización | SO, aplicaciones y datos | VM-hora + disco | Verificar plan y región |
| Azure | App Service | PaaS | Hospedaje y mantenimiento de plataforma | Aplicación y datos | Plan de servicio / capacidad | Verificar plan y región |
| Azure | Functions | FaaS / serverless | Ejecución e infraestructura | Funciones y configuración | Ejecuciones y consumo | Verificar plan y región |
| Azure | Azure Kubernetes Service (AKS) | Contenedores gestionados | Orquestador administrado según nivel | Contenedores, despliegues y nodos | Nodos y cargos del plan | Verificar plan y región |
| Azure | Azure SQL Database | Base de datos gestionada | Plataforma y motor administrados | Esquemas y datos | vCore, almacenamiento o DTU según nivel | Verificar plan y región |
| Azure | Blob Storage | Almacenamiento de objetos | Servicio de almacenamiento | Contenedores, objetos y accesos | GB-mes + operaciones | Verificar plan y región |
| Azure | Azure AI Foundry | IA gestionada | Plataforma de IA y modelos disponibles | Prompts, integraciones y datos | Tokens/servicios/recursos según modelo | Verificar plan y región |

**SaaS:** GitHub es un servicio de software accesible por navegador. Para el usuario, la unidad de cobro de planes de pago suele expresarse por usuario y mes, aunque existen planes gratuitos. No es necesario crear una máquina virtual o administrar su sistema operativo para utilizarlo; por eso se diferencia de los servicios de infraestructura que se identifican dentro de las consolas AWS y Azure. Debe anexarse una captura de su página de precios.

**Conclusión de B1:** el uso de servicios gestionados reduce la administración directa de infraestructura, pero no elimina la responsabilidad de configurar accesos, revisar precios y asegurar los datos. La selección depende de costos, flexibilidad y objetivos del proyecto.

## 6. Actividad B2. Cinco características esenciales del NIST

La definición NIST SP 800-145 señala cinco características esenciales del cómputo en la nube. Sus explicaciones para el reporte y las evidencias que se deben obtener son las siguientes:

| Característica | Explicación aplicada a AWS | Captura que se debe adjuntar | Estado |
|---|---|---|---|
| Autoservicio bajo demanda | El usuario puede iniciar el asistente de creación de una máquina virtual desde su cuenta sin solicitar físicamente un servidor. | Asistente EC2 listo antes de presionar Launch instance (cancelar sin crear) | Pendiente |
| Amplio acceso a la red | La consola y sus servicios de administración se consultan por red desde equipos autorizados; CloudShell es un ejemplo de terminal web. | Consola/CloudShell autenticado sin exponer credenciales | Pendiente |
| Agrupación de recursos | Las regiones y zonas representan infraestructura agrupada que AWS asigna a diversos clientes según la configuración. | Selector de regiones y zonas, México visible | Parcialmente respaldada por A1; falta captura específica requerida |
| Elasticidad rápida | Se puede modificar la capacidad de cómputo y configurar escalamiento para responder a mayores solicitudes. | Selector de tamaño de instancia o auto scaling, sin desplegar | Pendiente |
| Servicio medido | La plataforma contabiliza el uso y permite revisarlo en los paneles de facturación y presupuestos. | Billing / Cost Explorer con fecha y presupuesto | Parcialmente respaldada por A1/A2; falta completar evidencia requerida |

Estas características se **explican de forma teórica**; no se afirma haber ejecutado ni demostrado las cinco configuraciones. Referencia: [NIST SP 800-145](https://doi.org/10.6028/NIST.SP.800-145).

## 7. Actividad B3. Inventario, gastos y revisión de seguridad

La verificación final debe hacerse con la cuenta AWS autenticada y con la segunda cuenta de nube. Con las capturas conservadas no es posible asegurar el estado actual de los recursos.

| Verificación | Qué debe revisarse | Evidencia/resultado disponible |
|---|---|---|
| Inventario de recursos | Resource Explorer o Tag Editor, todas las regiones; registrar EC2, RDS, discos, S3, redes y balanceadores | **Pendiente**; no asumir que está vacío |
| Factura actual | Billing → Bills o Cost Explorer, periodo y fecha visible | **Pendiente**; los créditos anteriores no prueban la factura actual |
| Estado de presupuestos | Budgets con avisos y destinatarios completos, estado actual | Solo captura histórica parcial de dos presupuestos |
| Seguridad del repositorio | Revisar que no haya contraseñas, archivos `.env`, `.pem`, llaves API, tokens ni datos bancarios | Capturas públicas preparadas con identificador AWS oculto; revisión integral pendiente |
| Recursos innecesarios | Detener o eliminar recursos de prueba que ya no se necesiten, teniendo en cuenta los cargos de almacenamiento e IP | **Pendiente**; no se ha comprobado inventario en cero |
| Segundo proveedor | Inventario, facturación y presupuestos en otra cuenta propia | **Pendiente** |

Un presupuesto ayuda a detectar gastos; por sí solo **no detiene automáticamente los servicios**. Por esa razón, se recomienda monitorear recursos que puedan seguir cobrando incluso con una máquina virtual apagada.

## 8. Preguntas de análisis

### 8.1 ¿Conviene una cuenta compartida del equipo o una por integrante?

Para una práctica académica conviene que cada integrante utilice su propia cuenta de nube y que todo el equipo comparta el repositorio de GitHub. Una sola cuenta compartida puede facilitar que todos observen la misma factura, pero aumenta el riesgo de que alguien cambie recursos que usa otro compañero, de que se pierda el control de los cargos y de que se compartan contraseñas por error. Con cuentas individuales se pueden configurar alertas personales, distinguir el consumo y respetar las responsabilidades de acceso. La desventaja es que se debe mantener ordenada la documentación y comparar configuraciones de varias cuentas. Para este avance se utilizó una cuenta AWS y un repositorio compartible; falta documentar otras cuentas para cumplir el alcance completo de la guía.

### 8.2 ¿Cuánto más cara resultó México y cuándo conviene elegir esa región?

En la estimación de AWS, el total mensual fue de **92.97 USD** para México y **87.36 USD** para Estados Unidos. La diferencia fue de **5.61 USD**, equivalente a **6.42 %** respecto al precio estadounidense. El recurso con mayor diferencia fue **RDS**, con **3.04 USD** adicionales al mes en México. A pesar del costo mayor, elegiría una región mexicana si los usuarios principales están en México y las mediciones de latencia justifican esa ubicación, o si las necesidades de tratamiento y residencia de datos lo aconsejan. La Ley Federal de Protección de Datos Personales en Posesión de los Particulares exige atender las obligaciones de privacidad y transferencias, pero no significa por sí sola que todas las aplicaciones deban alojarse obligatoriamente dentro de México. **La comparación completa entre dos proveedores todavía está pendiente**, por lo que no es posible afirmar cuál nube es la más económica.

### 8.3 ¿Qué recursos continúan generando cargos al apagar una máquina virtual?

Apagar una instancia EC2 reduce o detiene determinados cargos asociados a sus horas de cómputo, pero no elimina todos los gastos. Pueden seguir cobrando los **volúmenes EBS**, las **instantáneas**, las **direcciones IPv4 públicas**, el **balanceador de carga**, las **bases de datos RDS** que permanezcan activas, los **objetos almacenados en S3** y las **puertas NAT**, si existen. Cada servicio tiene una unidad distinta: los discos y objetos se cobran principalmente por GB-mes, el balanceador por tiempo y uso, y las IP públicas por horas, entre otros conceptos. La transferencia de datos se factura si se produce tráfico facturable. Esto demuestra que detener una VM no equivale a dejar toda la infraestructura sin costo.

### 8.4 ¿Qué modelo de cómputo conviene para el proyecto del acortador de URLs?

Para la primera versión del acortador, un despliegue con **EC2 (IaaS)** es una opción entendible porque permite controlar el sistema operativo, instalar Python y FastAPI y examinar cómo funciona el servicio. EC2 se factura principalmente por tiempo de instancia y recursos asociados. La ventaja es su flexibilidad; la desventaja es que exige administrar actualizaciones, configuración, seguridad y disponibilidad. Más adelante, cuando el proyecto tenga que demostrar microservicios, contenedores y Kubernetes, convendría dividir las funciones en servicios y ejecutar los contenedores en una plataforma adecuada. Antes de contratar infraestructura hay que contrastar el costo de una instancia permanentemente encendida frente a servicios gestionados o serverless; en este momento la alternativa EC2 es **una decisión preliminar**, no una implementación confirmada.

### 8.5 ¿Cómo se puede limitar el gasto automáticamente si las alertas solo notifican?

AWS ofrece **AWS Budgets Actions**, que permite vincular acciones a umbrales de presupuesto. Una medida posible sería configurar una acción que restrinja el aprovisionamiento de nuevas instancias EC2 mediante una política IAM o que detenga instancias específicas EC2/RDS compatibles, después de conceder los permisos correspondientes. Para nuestro proyecto, empezaría configurando un presupuesto y sus avisos, después identificaría los recursos que se podrían detener sin perder información y finalmente aplicaría una acción con aprobación manual o automática, según el nivel de riesgo. Es necesario probar la configuración en un entorno seguro porque el uso de un Auto Scaling Group o de recursos adicionales puede impedir que una simple detención elimine todos los gastos. **Esta acción no se implementó todavía.** Referencia: [AWS Budgets Actions — documentación oficial](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html).

### 8.6 ¿Qué implica depender de capas gratuitas y cómo evitar quedarse sin nube?

Depender exclusivamente de la capa gratuita puede ser riesgoso porque sus límites, créditos y condiciones cambian. Por ejemplo, AWS introdujo en 2025 un modelo de créditos para nuevas cuentas, con un periodo de plan gratuito limitado, y Oracle documenta actualmente una asignación de **2 OCPU y 12 GB** para Ampere A1 en cuentas Always Free. Para evitar que esos cambios detengan el acortador de URLs, mantendría el código en GitHub, guardaría instrucciones de despliegue y archivos de configuración sin secretos, revisaría el vencimiento del crédito y prepararía una opción de ejecución local con contenedores. También convendría conservar respaldos de datos y evaluar una segunda nube antes de depender de un solo proveedor. Las capturas del avance muestran 120 USD de crédito histórico, pero se debe verificar el saldo actual. Referencias: [AWS Free Tier](https://aws.amazon.com/free/) y [Oracle Always Free](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm).

## 9. Lista de verificación de entrega

- [x] Evidencias de exploración de AWS conservadas (A1 parcial).
- [x] Evidencias de creación/listado de presupuestos AWS conservadas (A2 parcial).
- [x] Cálculo de costos AWS México y EE. UU. documentado (A3 parcial).
- [x] Explicaciones de modelos de servicio y cinco características NIST redactadas.
- [x] Seis respuestas de análisis redactadas, identificando limitaciones de las pruebas.
- [x] Conclusiones, fuentes, uso de IA y contribución individual incluidos.
- [ ] Comprobar facturación actual y saldo de créditos en AWS.
- [ ] Verificar y capturar umbrales, correo y vigencia de ambos presupuestos AWS.
- [ ] Confirmar alerta de gasto cero al superar 0.01 USD y alertas de capa gratuita.
- [ ] Crear/verificar una segunda cuenta propia de nube, capturas A1 y presupuestos A2.
- [ ] Cotizar los mismos recursos en México y EE. UU. con el segundo proveedor y guardar exportaciones.
- [ ] Registrar la cotización preliminar específica del acortador de URLs.
- [ ] Obtener 14 capturas B1 y una de SaaS con unidades de cobro y región.
- [ ] Obtener 5 capturas NIST B2, anotadas.
- [ ] Capturar inventario, facturación y presupuestos actuales B3 en cada cuenta.
- [ ] Revisar y confirmar que todas las capturas del repositorio público estén libres de credenciales.
- [ ] Completar bitácoras históricas únicamente si existen registros auténticos de las sesiones.
- [ ] Verificar cumplimiento de la instrucción docente sobre aportaciones de todos los integrantes; este avance no acredita commits de otras personas.

## 10. Conclusiones

La exploración de AWS permitió identificar su consola, la región de México y las herramientas de seguimiento de costos. Las capturas también muestran presupuestos creados y permiten comprobar una diferencia económica entre dos regiones para una arquitectura con EC2, RDS, S3, balanceador de carga y transferencia de datos.

La simulación resultó **6.42 % más costosa en México** que en Estados Unidos para los mismos componentes, dentro de las condiciones registradas por la calculadora. Esto demuestra que la elección de región puede modificar de manera importante el presupuesto de un proyecto, aunque también se deben considerar la ubicación de usuarios y el tratamiento de datos.

La práctica permite comprender que el uso de nube exige medidas preventivas: presupuestos, revisión de consumo, control de recursos y protección de credenciales. Para el acortador de URLs, estos principios servirán para elegir un despliegue adecuado y evitar gastos innecesarios. El trabajo documental está avanzado, pero **las actividades que requieren una segunda nube, capturas de modelos, inventario y validación de alertas siguen pendientes**; no sería correcto presentar esas verificaciones como realizadas.

## 11. Referencias

1. Ojeda Santillán R. *Práctica 1. Modelos de servicio y despliegue: exploración de consolas, calculadoras de costos y alertas de presupuesto*. Sistemas Distribuidos, ESCOM-IPN, grupo 7CV1; 2026. Documento proporcionado por el docente.
2. Mell P, Grance T. *The NIST Definition of Cloud Computing*. NIST SP 800-145. 2011. https://doi.org/10.6028/NIST.SP.800-145
3. Amazon Web Services. AWS Pricing Calculator. https://calculator.aws/
4. Amazon Web Services. Configuring budget actions. https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html
5. Amazon Web Services. AWS Free Tier. https://aws.amazon.com/free/
6. Microsoft Azure. Azure Pricing Calculator. https://azure.microsoft.com/pricing/calculator/
7. Microsoft Azure. Products available by region. https://azure.microsoft.com/en-us/explore/global-infrastructure/products-by-region/
8. Oracle Cloud. Always Free Resources. https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
9. Cámara de Diputados. Ley Federal de Protección de Datos Personales en Posesión de los Particulares, publicada el 20 de marzo de 2025. https://www.ordenjuridico.gob.mx/Documentos/Federal/html/wo125102.html

**Consulta de referencias web:** 11 de diciembre de 2026. Los importes y saldos de la cuenta AWS son históricos y provienen de las capturas aportadas, no de una consulta en vivo a la cuenta.

## 12. Uso de IA generativa

Se utilizó **ChatGPT** como herramienta de apoyo para organizar la información de 15 capturas, transcribir y verificar los subtotales de la estimación de AWS, calcular diferencias, explicar conceptos y redactar el informe. Las capturas de la cuenta AWS fueron realizadas previamente por el estudiante. La IA no se utilizó para generar capturas ficticias ni para declarar configuraciones no verificadas. Las secciones de otras plataformas se incorporaron únicamente como guía y permanecen pendientes de evidencia.

## 13. Tabla de contribución y bitácora

| Responsable | Contribución documentada | Estado |
|---|---|---|
| Hugo Santos Garduño (`HugoS00`) | Trabajo registrado de AWS; aportó las 15 capturas, revisó los cálculos y organiza la entrega de la Práctica 1. | Avance individual |
| Peña Reyes Oscar Yishaq | Integrante del equipo; no se adjudican capturas, configuraciones ni commits sin evidencia. | Participación en esta práctica sin verificar |
| Ángel Pérez Alejandro | Integrante del equipo; no se adjudican capturas, configuraciones ni commits sin evidencia. | Participación en esta práctica sin verificar |

Se incluye la bitácora de organización del **11 de diciembre de 2026**, que se enlaza aquí: [Bitácora de revisión](../../bitacora/2026-12-11.md). No sustituye bitácoras que debieron elaborarse en las sesiones de septiembre.
