# Práctica 3: Modelos de servicio y modelos de despliegue en la nube

**Instituto Politécnico Nacional · Escuela Superior de Cómputo**

| | |
|---|---|
| Carrera | Ingeniería en Sistemas Computacionales |
| Academia / Unidad de aprendizaje | Sistemas Distribuidos |
| Equipo | 11 |
| Alumnos | Ángel Pérez Alejandro, Santos Garduño Hugo, Peña Reyes Óscar Yishaq |
| Grupo | 7CV1 |
| Plan de estudios | 2020 |
| Fecha | 01/12/2026 |
| Profesor | Ojeda Santillán Rodrigo |

## Contenido del repositorio

- `README.md`: este reporte.
- [`evidencias/`](evidencias): capturas de pantalla y el mapa conceptual que se muestran en el reporte.
- [`codigos/`](codigos): código de la función serverless desplegada en AWS Lambda y el evento de prueba.

## Índice

- [2. Actividad 1 – Modelos de servicio](#2-actividad-1--modelos-de-servicio)
  - [2.1 Investigación de los ocho modelos de servicio](#21-investigación-de-los-ocho-modelos-de-servicio)
  - [2.2 Mapa conceptual](#22-mapa-conceptual)
  - [2.3 Tabla comparativa](#23-tabla-comparativa)
- [3. Actividad 2 – Modelos de despliegue](#3-actividad-2--modelos-de-despliegue)
  - [3.1 Fichas de los modelos de despliegue](#31-fichas-de-los-modelos-de-despliegue)
  - [3.2 Preguntas de análisis](#32-preguntas-de-análisis)
- [4. Actividad 3 – Exploración de AWS y Azure](#4-actividad-3--exploración-de-aws-y-azure)
  - [4.2 Paneles principales](#42-paneles-principales)
  - [4.3 Cómo localizar cada servicio](#43-cómo-localizar-cada-servicio)
  - [4.4 Servicios encontrados](#44-servicios-encontrados)
  - [4.5 Región de México](#45-región-de-méxico)
- [5. Actividad 4 – Creación de un recurso en la nube](#5-actividad-4--creación-de-un-recurso-en-la-nube)
  - [5.1 Función serverless en AWS Lambda (Opción B)](#51-función-serverless-en-aws-lambda-opción-b)
- [6. Actividad 5 – Ensayo: el mercado cloud y la oportunidad para México](#6-actividad-5--ensayo-el-mercado-cloud-y-la-oportunidad-para-méxico)
- [7. Conclusiones](#7-conclusiones)
- [8. Referencias](#8-referencias)

# 2. Actividad 1 – Modelos de servicio

## 2.1 Investigación de los ocho modelos de servicio

La siguiente tabla resume, para cada modelo, su definición, un caso de uso donde es la mejor opción y su principal limitación.

| **Modelo** | **Definición**                                                                                                                                                                 | **Mejor caso de uso**                                                            | **Limitación / desventaja**                                                                             |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| **IaaS**   | Infraestructura virtualizada bajo demanda: máquinas virtuales, discos, redes y balanceadores. El usuario instala y administra el sistema operativo y todo lo que corre encima. | Migrar un sistema heredado ("lift & shift") o necesitar control total del SO.    | Mayor carga operativa: parches, seguridad del SO, escalado y respaldos son responsabilidad del usuario. |
| **PaaS**   | Plataforma administrada para desplegar aplicaciones: el proveedor gestiona SO, runtime y escalado; el usuario sube código.                                                     | API web o sitio que se quiere publicar rápido sin administrar servidores.        | Menor control sobre el entorno y riesgo de dependencia del proveedor (lock-in).                         |
| **SaaS**   | Software terminado entregado por suscripción a través del navegador o apps.                                                                                                    | Correo, ofimática, CRM o videoconferencia para una organización.                 | Personalización limitada y los datos residen en la plataforma del proveedor.                            |
| **FaaS**   | Funciones sin servidor que se ejecutan ante eventos (HTTP, colas, archivos); se cobra por invocación y tiempo de ejecución.                                                    | Procesos intermitentes: webhooks, procesamiento de imágenes, tareas programadas. | Arranques en frío, límites de tiempo de ejecución y dificultad para depurar.                            |
| **CaaS**   | Orquestación gestionada de contenedores, generalmente Kubernetes; el proveedor opera el plano de control.                                                                      | Microservicios que deben escalar y desplegarse de forma portable.                | Curva de aprendizaje alta y costo de los nodos aun con poca carga.                                      |
| **DBaaS**  | Bases de datos relacionales o NoSQL operadas por el proveedor (respaldos, réplicas, parches).                                                                                  | Backend de una aplicación que necesita alta disponibilidad sin DBA dedicado.     | Costo mayor que una BD autogestionada y opciones de configuración restringidas.                         |
| **AIaaS**  | Modelos de IA (lenguaje, visión, voz) consumidos vía API o plataformas de entrenamiento gestionadas.                                                                           | Agregar un chatbot, resumen de textos o reconocimiento de imágenes a una app.    | Costo por token/llamada, privacidad de datos y dependencia del modelo del proveedor.                    |
| **XaaS**   | Concepto paraguas: cualquier capacidad entregada como servicio (DRaaS, NaaS, SECaaS, UCaaS, HaaS).                                                                             | Externalizar funciones completas como recuperación ante desastres o seguridad.   | Proliferación de contratos y proveedores; la gobernanza se vuelve compleja.                             |

*Tabla 1. Características de los modelos de servicio.*

## 2.2 Mapa conceptual

El mapa muestra la progresión de abstracción de IaaS a SaaS: conforme se avanza hacia abajo el usuario gestiona menos capas y el proveedor más. CaaS se ubica entre IaaS y PaaS (el usuario ya no administra servidores, pero sí sus contenedores), y FaaS entre PaaS y SaaS (el usuario solo escribe una función). DBaaS y AIaaS son servicios especializados de nivel plataforma: se consumen desde cualquiera de los otros modelos. XaaS es el concepto que engloba toda la oferta.

![Figura 1](evidencias/Figura_1_mapa_conceptual.png)

*Figura 1. Mapa conceptual de los modelos de servicio (elaboración propia).*

## 2.3 Tabla comparativa

| **Modelo** | **Tú gestionas**                                      | **Proveedor gestiona**                                | **Ejemplo AWS**                | **Ejemplo Azure**                 | **Ejemplo GCP**                |
|------------|-------------------------------------------------------|-------------------------------------------------------|--------------------------------|-----------------------------------|--------------------------------|
| **IaaS**   | SO, parches, runtime, middleware, app y datos         | Hardware, red física, virtualización, centro de datos | Amazon EC2                     | Azure Virtual Machines            | Compute Engine                 |
| **PaaS**   | Código de la aplicación, configuración y datos        | SO, runtime, escalado, balanceo, parches              | AWS Elastic Beanstalk          | Azure App Service                 | App Engine                     |
| **SaaS**   | Usuarios, configuración y datos propios               | Toda la aplicación y su infraestructura               | Amazon Connect                 | Microsoft 365 / Dynamics 365      | Google Workspace               |
| **FaaS**   | Código de la función y sus disparadores               | Servidores, escalado automático a cero, runtime       | AWS Lambda                     | Azure Functions                   | Cloud Run functions            |
| **CaaS**   | Imágenes de contenedor, manifiestos, nodos de trabajo | Plano de control de Kubernetes, actualizaciones       | Amazon EKS / ECS               | Azure Kubernetes Service (AKS)    | Google Kubernetes Engine (GKE) |
| **DBaaS**  | Esquema, consultas, índices, usuarios                 | Instalación, respaldos, réplicas, parches             | Amazon RDS / Aurora / DynamoDB | Azure SQL Database / Cosmos DB    | Cloud SQL / Firestore          |
| **AIaaS**  | Prompts, datos de entrada, integración en la app      | Modelos, GPUs, entrenamiento, escalado                | Amazon Bedrock / SageMaker     | Azure OpenAI en Microsoft Foundry | Vertex AI                      |

*Tabla 2. Comparativa de responsabilidades y servicios por proveedor.*

# 3. Actividad 2 – Modelos de despliegue

## 3.1 Fichas de los modelos de despliegue

| **Modelo**      | **Definición (propia)**                                                                                      | **Ventajas**                                                    | **Desventajas**                                                   | **Quién se beneficia**                          | **Ejemplo real**                                         |
|-----------------|--------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|-------------------------------------------------------------------|-------------------------------------------------|----------------------------------------------------------|
| **Público**     | Recursos compartidos entre muchos clientes, operados por un proveedor y consumidos por internet.             | Sin inversión inicial, escala casi ilimitada, pago por uso.     | Menor control, dependencia del proveedor, costos variables.       | Startups, PyMEs, proyectos escolares.           | Netflix en AWS.                                          |
| **Privado**     | Infraestructura de nube dedicada a una sola organización, en sus instalaciones o en un tercero.              | Control total, cumplimiento regulatorio, aislamiento.           | Alta inversión (CAPEX) y personal especializado.                  | Bancos, gobierno, defensa.                      | Nubes OpenStack en operadores de telecomunicaciones.     |
| **Híbrido**     | Combinación de nube privada/on-premise con nube pública, orquestadas como un solo entorno.                   | Datos sensibles en casa y elasticidad pública para picos.       | Complejidad de integración, redes y seguridad.                    | Salud, finanzas, retail con picos estacionales. | Azure Arc / AWS Outposts en hospitales y bancos.         |
| **Multi-cloud** | Uso simultáneo de dos o más proveedores públicos.                                                            | Evita lock-in, mejor precio/servicio por carga, resiliencia.    | Gestión, costos y seguridad más complejos; habilidades múltiples. | Empresas medianas y grandes.                    | Uso de Terraform para desplegar en AWS y Azure a la vez. |
| **Distribuido** | Servicios de una nube pública ejecutándose en varias ubicaciones físicas, administrados desde un solo plano. | Baja latencia y residencia de datos con operación centralizada. | Disponibilidad limitada de servicios en sitios remotos.           | Gobiernos, manufactura, telecom.                | Oracle Distributed Cloud, Azure Local, AWS Local Zones.  |
| **Edge**        | Procesamiento cerca de donde se generan los datos (borde de la red).                                         | Latencia mínima, menor ancho de banda, operación sin conexión.  | Gestión de miles de nodos, seguridad física.                      | Automotriz, manufactura, retail, telecom 5G.    | AWS Wavelength con operadores 5G.                        |
| **Soberano**    | Nube cuyos datos, operación y personal quedan dentro de la jurisdicción de un país.                          | Cumplimiento legal y control nacional sobre los datos.          | Más costosa y con menos servicios disponibles.                    | Gobierno, salud, sector público.                | AWS European Sovereign Cloud, Bleu en Francia.           |
| **Comunitario** | Infraestructura compartida por organizaciones con requisitos comunes.                                        | Costos compartidos y cumplimiento común.                        | Gobernanza compleja, hoy absorbido por soberano/industrial.       | Universidades, agencias de gobierno.            | AWS GovCloud (US), nubes académicas HPC.                 |

*Tabla 3. Fichas de los modelos de despliegue.*

## 3.2 Preguntas de análisis

### a) ¿Por qué una empresa mexicana del sector salud podría preferir una nube híbrida?

Un hospital o aseguradora maneja expedientes clínicos, que la ley mexicana considera datos personales sensibles; además debe atender la NOM-024-SSA3 sobre sistemas de información de registro electrónico para la salud. Con una nube híbrida puede mantener el expediente clínico y los sistemas críticos (por ejemplo, el PACS de imagenología, que mueve archivos enormes dentro del hospital) en infraestructura propia o privada, con control físico y latencia baja, y al mismo tiempo usar la nube pública para cargas menos sensibles o elásticas: portal de citas, analítica con datos anonimizados, respaldos cifrados y modelos de IA. Así obtiene escalabilidad sin perder control sobre lo regulado, y reduce el riesgo de que una caída de internet detenga la atención de pacientes.

### b) Ventaja y desafío del modelo multi-cloud

La principal ventaja es reducir la dependencia de un solo proveedor: la organización puede elegir el mejor servicio de cada nube (por ejemplo, IA en una y bases de datos en otra), negociar mejores precios y resistir una caída regional de un proveedor moviendo cargas a otro. Su principal desafío es la complejidad operativa: cada nube tiene su propia consola, modelo de identidades, red y facturación, por lo que se necesitan herramientas de abstracción como Terraform/OpenTofu o Kubernetes, personal con habilidades en varias plataformas y una gobernanza de costos y seguridad unificada, además, mover datos entre nubes genera cargos de salida (egress).

### c) Regiones en Querétaro y soberanía de datos en México

La llegada de AWS, Azure, Google Cloud y Alibaba a Querétaro permite que los datos de empresas y dependencias mexicanas se almacenen físicamente en territorio nacional, lo que reduce latencia, facilita auditorías y elimina la necesidad de transferencias internacionales para muchas cargas. Sin embargo, la residencia física no equivale a soberanía plena: los proveedores siguen siendo empresas extranjeras sujetas a leyes de su país de origen (como la CLOUD Act de EE.UU.), y el control operativo y de llaves de cifrado puede seguir fuera de México.

Respecto a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares —cuya nueva versión se publicó en el DOF el 20 de marzo de 2025 y trasladó las funciones del INAI a la Secretaría Anticorrupción y Buen Gobierno—, alojar datos en México ayuda, pero no es suficiente por sí mismo. El cumplimiento depende de obligaciones del responsable: aviso de privacidad, consentimiento (especialmente para datos sensibles), contratos con el proveedor como "persona encargada", medidas de seguridad, atención de derechos ARCO y control de transferencias. Es decir, la región local es una medida técnica útil, pero el cumplimiento sigue siendo responsabilidad compartida y principalmente del dueño de los datos.

### d) Escenarios donde el edge computing supera al cloud centralizado

El edge conviene cuando la latencia, el ancho de banda o la conectividad son críticos. En la **industria automotriz y de manufactura** (muy presente en el Bajío), las líneas de producción usan visión artificial para detectar defectos en milisegundos; enviar cada imagen a una región lejana sería lento y costoso, por lo que se procesa en servidores edge dentro de la planta y solo se envían resultados a la nube. En **telecomunicaciones y retail**, las redes 5G con AWS Wavelength o Azure Edge Zones permiten videojuegos en la nube, realidad aumentada y cobro sin cajeros con latencias de un solo dígito de milisegundos. También en **salud** (monitoreo de pacientes en tiempo real) y **energía/minería** (sitios remotos con conectividad intermitente) el edge permite seguir operando aun sin enlace a la nube central.

# 4. Actividad 3 – Exploración de AWS y Azure

Para esta actividad se usaron las cuentas de AWS y Azure for students

## 4.2 Paneles principales

![Captura 1a](evidencias/Captura_1a.png)

*Captura 1a – AWS Console Home (consola principal, mostrando región y saldo de créditos). Panel de EC2: región Estados Unidos (Ohio, us-east-2) y créditos restantes del plan gratuito (120 USD, 177 días).*

![Captura 1b](evidencias/Captura_1b.png)

*Captura 1b – AWS Console Home (consola principal, mostrando región y saldo de créditos). Configuración de la cuenta de AWS: créditos restantes y días del plan gratuito.*

![Captura 1c](evidencias/Captura_1c.png)

*Captura 1c – Panel de EC2: las instancias se lanzarán en Estados Unidos (Ohio), región dividida en las zonas de disponibilidad us-east-2a, us-east-2b y us-east-2c.*

![Captura 2a](evidencias/Captura_2a.png)

*Captura 2a – Azure Portal, página de inicio (Home) con la suscripción "Azure for Students". Suscripción Azure for Students activa (rol Propietario, directorio Instituto Politécnico Nacional).*

![Captura 2b](evidencias/Captura_2b.png)

*Captura 2b – Azure Portal, página de inicio (Home) con la suscripción "Azure for Students". Cost Management: créditos restantes de Azure for Students (84.91 de 100 USD).*

## 4.3 Cómo localizar cada servicio

En ambas consolas lo más rápido es usar la barra de búsqueda superior. En AWS además se pueden ver todos los servicios agrupados por categoría en el menú **Services** (Compute, Containers, Database, Machine Learning…). En Azure, el menú **All services** agrupa por categorías equivalentes.

| **Modelo** | **En AWS escribe…**              | **En Azure escribe…**            | **Qué capturar**                                         |
|------------|----------------------------------|----------------------------------|----------------------------------------------------------|
| **IaaS**   | EC2 → Instances                  | Virtual machines                 | Lista de instancias / botón "Launch instance" o "Create" |
| **PaaS**   | Elastic Beanstalk                | App Services                     | Pantalla de creación de entorno / web app                |
| **FaaS**   | Lambda                           | Function App                     | Pantalla "Create function"                               |
| **CaaS**   | EKS (Elastic Kubernetes Service) | Kubernetes services (AKS)        | Pantalla de creación de clúster (no lo crees)            |
| **DBaaS**  | RDS / DynamoDB                   | SQL databases / Azure Cosmos DB  | Pantalla de creación con la opción gratuita visible      |
| **AIaaS**  | Amazon Bedrock                   | Azure OpenAI / Microsoft Foundry | Catálogo de modelos                                      |

*Tabla 4. Ruta para encontrar cada servicio en las consolas.*

> **Precaución:** en la exploración de EKS, AKS, RDS y Bedrock solo entra a la pantalla de creación para tomar la captura; **no** completes la creación. EKS cobra por hora el plano de control y no forma parte de lo gratuito; un clúster AKS o una base RDS olvidada consumen créditos rápidamente.

![Captura 3a](evidencias/Captura_3a.png)

*Captura 3a – AWS – EC2 (IaaS). Lista de instancias de EC2 en Ohio con el botón «Lanzar instancias».*

![Captura 3b](evidencias/Captura_3b.png)

*Captura 3b – AWS – EC2 (IaaS). Formulario «Lanzar una instancia»: AMI Amazon Linux 2023, tipo t3.micro, grupo de seguridad y volumen de 8 GiB.*

![Captura 4a](evidencias/Captura_4a.png)

*Captura 4a – AWS – Elastic Beanstalk (PaaS). Creación de entorno: modo de implementación Estándar (elegible para el nivel gratuito) o Clúster (impulsado por EKS).*

![Captura 4b](evidencias/Captura_4b.png)

*Captura 4b – AWS – Elastic Beanstalk (PaaS). Nombre de la aplicación y detalles de la plataforma (Node.js sobre Amazon Linux).*

![Captura 5a](evidencias/Captura_5a.png)

*Captura 5a – AWS – Lambda (FaaS). «Crear función»: opción Crear desde cero, nombre y tiempos de ejecución administrados por AWS.*

![Captura 5b](evidencias/Captura_5b.png)

*Captura 5b – AWS – Lambda (FaaS). Versión ejecutable (Node.js) y procesamiento sin servidor predeterminado.*

![Captura 6a](evidencias/Captura_6a.png)

*Captura 6a – AWS – EKS (CaaS). «Crear clúster de EKS»: configuración rápida con modo automático, nombre y versión de Kubernetes.*

![Captura 6b](evidencias/Captura_6b.png)

*Captura 6b – AWS – EKS (CaaS). Roles de IAM, VPC y subredes en tres zonas de disponibilidad (el clúster no se creó).*

![Captura 7a](evidencias/Captura_7a.png)

*Captura 7a – AWS – RDS o DynamoDB (DBaaS). DynamoDB, «Crear tabla»: nombre de la tabla y clave de partición.*

![Captura 7b](evidencias/Captura_7b.png)

*Captura 7b – AWS – RDS o DynamoDB (DBaaS). Tabla practica3 en creación dentro de DynamoDB.*

![Captura 8](evidencias/Captura_8.png)

*Captura 8 – AWS – Amazon Bedrock (AIaaS). Consola de Amazon Bedrock con los modelos más recientes de distintos proveedores.*

![Captura 9a](evidencias/Captura_9a.png)

*Captura 9a – Azure – Virtual machines (IaaS). «Crear una máquina virtual»: suscripción Azure for Students, grupo de recursos y región Mexico Central.*

![Captura 9b](evidencias/Captura_9b.png)

*Captura 9b – Azure – Virtual machines (IaaS). Zona de disponibilidad, tipo de seguridad e imagen Ubuntu Server 24.04 LTS.*

![Captura 10a](evidencias/Captura_10a.png)

*Captura 10a – Azure – App Service (PaaS). «Crear aplicación web»: publicación por código, pila Node, Linux y región Mexico Central.*

![Captura 10b](evidencias/Captura_10b.png)

*Captura 10b – Azure – App Service (PaaS). Plan de precios Gratis F1 del App Service.*

![Captura 11a](evidencias/Captura_11a.png)

*Captura 11a – Azure – Function App (FaaS). Planes de hospedaje de una aplicación de funciones (Consumo flexible, Premium, App Service, Container Apps y Consumo).*

![Captura 11b](evidencias/Captura_11b.png)

*Captura 11b – Azure – Function App (FaaS). «Crear aplicación de funciones (Consumo flexible)»: región Mexico Central y Node.js 26 LTS.*

![Captura 12a](evidencias/Captura_12a.png)

*Captura 12a – Azure – AKS (CaaS). «Crear un clúster de Kubernetes»: configuración preestablecida Desarrollo/pruebas.*

![Captura 12b](evidencias/Captura_12b.png)

*Captura 12b – Azure – AKS (CaaS). Región Mexico Central, plan de tarifa de AKS Gratis y versión de Kubernetes (el clúster no se creó).*

![Captura 13a](evidencias/Captura_13a.png)

*Captura 13a – Azure – SQL Database / Cosmos DB (DBaaS). Azure Cosmos DB for NoSQL: tipo de carga de trabajo Aprendizaje y suscripción Azure for Students.*

![Captura 13b](evidencias/Captura_13b.png)

*Captura 13b – Azure – SQL Database / Cosmos DB (DBaaS). Opción «Aplicar descuento del nivel Gratis» (1000 RU/s y 25 GB gratuitos).*

![Captura 14](evidencias/Captura_14.png)

*Captura 14 – Azure – Azure OpenAI / Foundry (AIaaS). «Crear Azure OpenAI» desde Microsoft Foundry, con el aviso de registro del proveedor Cognitive Services en la suscripción.*

## 4.4 Servicios encontrados

| **Proveedor** | **Servicio**                     | **Modelo** | **¿Capa gratuita?**                                                                                           | **Uso en un proyecto real**                                   |
|---------------|----------------------------------|------------|---------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| AWS           | Amazon EC2                       | IaaS       | Sí: tipos marcados "Free tier eligible" (t3.micro, t3.small, t4g.micro, t4g.small, etc.) con cargo a créditos | Servidor de una API o de un juego multijugador pequeño.       |
| AWS           | Elastic Beanstalk                | PaaS       | El servicio no cobra; se pagan los recursos que crea (EC2, balanceador), cubiertos por créditos               | Desplegar una app Node.js/Express sin administrar servidores. |
| AWS           | AWS Lambda                       | FaaS       | Sí, siempre gratis: 1 millón de solicitudes y 400,000 GB-s al mes                                             | Webhook que procesa pagos o envía correos de verificación.    |
| AWS           | Amazon EKS                       | CaaS       | No (el plano de control cobra por hora)                                                                       | Orquestar microservicios de un sistema de e-commerce.         |
| AWS           | Amazon RDS / DynamoDB            | DBaaS      | RDS con cargo a créditos; DynamoDB tiene 25 GB siempre gratis                                                 | Base de datos de usuarios y pedidos de una app.               |
| AWS           | Amazon Bedrock                   | AIaaS      | Con cargo a créditos (pago por token)                                                                         | Chatbot de soporte o resumen automático de documentos.        |
| Azure         | Virtual Machines                 | IaaS       | Sí: 750 h/mes de B1s, B2pts v2 y B2ats v2                                                                     | Servidor web o de pruebas para prácticas de redes.            |
| Azure         | App Service                      | PaaS       | Sí: plan F1 (Free) para apps web pequeñas                                                                     | Publicar el sitio de un proyecto escolar.                     |
| Azure         | Azure Functions                  | FaaS       | Sí: 1 millón de ejecuciones al mes                                                                            | API ligera que responde peticiones HTTP.                      |
| Azure         | AKS                              | CaaS       | Plano de control en nivel Free sin costo; los nodos (VMs) se pagan                                            | Despliegue de contenedores para un sistema distribuido.       |
| Azure         | Azure SQL Database / Cosmos DB   | DBaaS      | Sí: oferta gratuita de SQL Database y nivel gratuito de Cosmos DB                                             | Almacenar datos de sensores o de una app móvil.               |
| Azure         | Azure OpenAI (Microsoft Foundry) | AIaaS      | Con cargo a créditos; su disponibilidad en Azure for Students puede estar restringida                         | Asistente que responde dudas de alumnos.                      |

*Tabla 5. Servicios identificados en AWS y Azure. Verifica la columna de capa gratuita en la pantalla de cada servicio, ya que las ofertas cambian.*

## 4.5 Región de México

- **AWS:** abre el selector de región (esquina superior derecha) y localiza **México (Central) – mx-central-1**, ubicada en Querétaro. Es una región de suscripción opcional (opt-in): si aparece deshabilitada, habilítala en **nombre de la cuenta → Account → AWS Regions → Mexico (Central) → Enable**. Tarda unos minutos.

- **Azure:** en cualquier formulario de creación abre la lista **Region** y localiza **Mexico Central** (Querétaro). También se ve en el mapa de azure.microsoft.com/explore/global-infrastructure. Ojo: puede aparecer en la lista y aun así no estar permitida para tu suscripción de estudiante; documenta ese hallazgo si ocurre.

![Captura 15a](evidencias/Captura_15a.png)

*Captura 15a – Selector de regiones de AWS mostrando México (Central). Intento de acceso a la región mx-central-1: el inicio de sesión responde con error 400.*

![Captura 15b](evidencias/Captura_15b.png)

*Captura 15b – Selector de regiones de AWS mostrando México (Central). AWS Global View, que lista las regiones de la cuenta, requiere un plan de pago.*

![Captura 15c](evidencias/Captura_15c.png)

*Captura 15c – Selector de regiones de AWS mostrando México (Central). Configuración de EC2: las regiones y zonas ahora se administran desde AWS Global View.*

![Captura 16](evidencias/Captura_16.png)

*Captura 16 – Lista de regiones de Azure mostrando Mexico Central. Al crear una máquina virtual con la suscripción Azure for Students, la región (Mexico) Mexico Central aparece en la lista y se puede seleccionar sin restricciones; también se aceptó en App Service, Functions y AKS.*

# 5. Actividad 4 – Creación de un recurso en la nube

## 5.1 Función serverless en AWS Lambda (Opción B)

### Paso 1. Crear la función

![Captura A1a](evidencias/Captura_A1a.png)

*Captura A1a – Formulario «Crear función» (Event Functions) en la región us-east-2 (Ohio): opción Crear desde cero, nombre practica3-saludo y versión ejecutable Python 3.15.*

![Captura A1b](evidencias/Captura_A1b.png)

*Captura A1b – Configuración adicional: arquitectura ARM64 activada y rol de ejecución predeterminado con permisos básicos de Lambda.*

### Paso 2. Escribir el código

El código de la función está en [`codigos/lambda_function.py`](codigos/lambda_function.py). Lee el parámetro `nombre` de la URL (si no viene, usa «Alumno ESCOM»), obtiene la hora del centro de México y devuelve un JSON con el nombre, la fecha y hora, el proveedor, la región y un mensaje de bienvenida.

El evento usado para la prueba dentro de la consola está en [`codigos/evento_prueba.json`](codigos/evento_prueba.json).

![Captura A2a](evidencias/Captura_A2a.png)

*Captura A2a – Código de lambda_function.py desplegado en el editor de la consola.*

![Captura A2b](evidencias/Captura_A2b.png)

*Captura A2b – Resultado del evento de prueba «prueba»: Status Succeeded y statusCode 200 con el nombre Juan.*

### Paso 3. Configurar el trigger HTTP con API Gateway

![Captura A3a](evidencias/Captura_A3a.png)

*Captura A3a – Configuración del desencadenador: API Gateway con una API nueva de tipo HTTP.*

![Captura A3b](evidencias/Captura_A3b.png)

*Captura A3b – Desencadenador practica3-saludo-API agregado, con el punto de enlace https://77ipcs69sh.execute-api.us-east-2.amazonaws.com/default/practica3-saludo.*

### Paso 4. Invocar desde el navegador

![Captura A4](evidencias/Captura_A4.png)

*Captura A4 – Respuesta JSON en el navegador con la URL visible. Sin el parámetro nombre, la función usa el valor predeterminado «Alumno ESCOM»; la región es us-east-2.*

### Paso 5. Eliminar los recursos

1.  **API Gateway** → APIs → selecciona practica3-saludo-API → **Delete**.

2.  **Lambda** → Functions → selecciona practica3-saludo → **Actions → Delete**.

3.  **CloudWatch** → Log groups → borra /aws/lambda/practica3-saludo.

4.  (Opcional) **IAM** → Roles → borra el rol practica3-saludo-role-….

![Captura A5a](evidencias/Captura_A5a.png)

*Captura A5a – Eliminación de la API practica3-saludo-API en API Gateway.*

![Captura A5b](evidencias/Captura_A5b.png)

*Captura A5b – Eliminación de la función practica3-saludo en Lambda.*

![Captura A5c](evidencias/Captura_A5c.png)

*Captura A5c – Eliminación del grupo de registros /aws/lambda/practica3-saludo en CloudWatch.*

# 6. Actividad 5 – Ensayo: el mercado cloud y la oportunidad para México

El mercado de infraestructura en la nube vive su etapa de mayor crecimiento. Según Synergy Research Group, en el tercer trimestre de 2026 el gasto empresarial en servicios de infraestructura cloud llegó a unos 167,700 millones de dólares, 55% más que un año antes. AWS mantiene el liderazgo con 26% del mercado, seguido por Microsoft Azure con 19% y Google Cloud con 16%. Sin embargo, la tendencia es clara: Amazon conserva el primer lugar, pero Microsoft y Google crecen a tasas mucho mayores y le han ido quitando participación trimestre tras trimestre.

Detrás de los tres grandes aparece un segundo grupo que hace unos años parecía marginal. Oracle se ha convertido en uno de los proveedores de más rápido crecimiento gracias a sus contratos de infraestructura para IA, y junto a él surgieron los llamados "neoclouds": empresas como CoreWeave, Nebius o Crusoe que no buscan ofrecer cientos de servicios, sino algo muy concreto y escaso, que es acceso masivo a GPUs para entrenar y ejecutar modelos. Su existencia demuestra que el mercado ya no se mide solo en máquinas virtuales y almacenamiento, sino en capacidad de cómputo acelerado.

La inteligencia artificial generativa es la causa de este cambio. Synergy estima que los servicios específicos de IA ya representan cerca de una tercera parte del mercado total, y que desde el lanzamiento de ChatGPT el mercado ha crecido 185%, después de años en que su ritmo de crecimiento venía bajando. Entrenar un modelo grande requiere miles de GPUs conectadas con redes de muy baja latencia, mucha energía y sistemas de enfriamiento especializados; ninguna empresa común puede construir eso, así que lo renta en la nube. Por eso Microsoft anunció inversiones de alrededor de 80,000 millones de dólares en centros de datos para IA en su año fiscal 2025: quien tenga la capacidad instalada capturará la demanda de modelos como servicio (AIaaS), que hoy es la categoría de mayor crecimiento. Desde la perspectiva de esta práctica, la IA también está desdibujando los modelos de servicio: un mismo producto, como Azure OpenAI o Amazon Bedrock, combina infraestructura, plataforma y software en una sola API.

México está en una posición privilegiada para aprovechar esta ola. En poco más de un año, Azure, Google Cloud, AWS y Alibaba abrieron regiones en Querétaro, y AWS anunció una inversión de 5,000 millones de dólares. Para un egresado de Ingeniería en Sistemas Computacionales esto significa empleos que antes solo existían en el extranjero: arquitectos de soluciones, ingenieros de plataforma y DevOps, especialistas en seguridad cloud, ingenieros de datos y, cada vez más, ingenieros de operaciones de centros de datos. También abre la puerta a startups mexicanas que pueden ofrecer servicios con baja latencia y con los datos dentro del país, algo valioso para sectores regulados como salud, banca y gobierno.

Para aprovecharlo, considero que durante la carrera debo desarrollar cuatro competencias. Primero, dominar los fundamentos: redes, Linux y sistemas distribuidos, que son la base de cualquier nube. Segundo, infraestructura como código y contenedores (Terraform, Docker y Kubernetes), porque permiten trabajar en varios proveedores a la vez. Tercero, seguridad y gestión de costos (FinOps), ya que un error de configuración puede exponer datos o generar facturas enormes. Y cuarto, integrar servicios de IA en aplicaciones reales. Las certificaciones de nivel inicial, como AWS Certified Cloud Practitioner o Microsoft Azure Fundamentals (AZ-900), junto con los créditos para estudiantes, son una forma accesible de empezar. La nube ya no es una tecnología del futuro: es la infraestructura sobre la que se construirá la próxima década de software en México.

# 7. Conclusiones

Aprendí a crear una función serverless en AWS Lambda me gusto porque mostró la ventaja del modelo FaaS: la función estuvo disponible en minutos sin administrar ningún servidor, mientras que una máquina virtual (IaaS) habría requerido configurar firewall, SSH e instalar software, a cambio de control total. También me quedó claro que la gestión de costos es parte del trabajo: las restricciones de región de Azure for Students, los créditos con vencimiento de AWS y la obligación de eliminar recursos al terminar es bastante importante porque si no se pueden consumir los créditos aunque tenga configuradas las alertas y por último el análisis de despliegue y de mercado mostró que la nube en México está empezando a entrar en una nueva etapa con regiones locales, nuevas reglas de protección de datos y una demanda creciente de cómputo para IA, lo que representa una oportunidad profesional concreta para los egresados de nuestra carrera.

# 8. Referencias

Amazon Web Services. (2025). *Now open — AWS Mexico (Central) Region*. AWS News Blog. https://aws.amazon.com/blogs/

Amazon Web Services. (2026). *AWS Free Tier FAQs*. https://aws.amazon.com/free/faqs/

Amazon Web Services. (2026). *Track your Free Tier usage for Amazon EC2*. Amazon EC2 User Guide. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html

Cámara de Diputados del H. Congreso de la Unión. (2025, 20 de marzo). *Ley Federal de Protección de Datos Personales en Posesión de los Particulares*. Diario Oficial de la Federación. https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf

Flexera. (2025). *State of the Cloud Report 2025*. https://www.flexera.com

Mell, P., y Grance, T. (2011). *The NIST definition of cloud computing* (NIST Special Publication 800-145). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-145

Microsoft. (2026). *Azure for Students*. https://azure.microsoft.com/free/students/

Microsoft. (2026). *Create services included with Azure free account*. Microsoft Learn. https://learn.microsoft.com/azure/cost-management-billing/manage/create-free-services

Manvi, S., y Shyam, G. K. (2021). *Cloud computing: Concepts and technologies*. CRC Press.

Synergy Research Group / TechInsights. (2026, 30 de octubre). *Global cloud market reaches \$167.7 billion in Q3 2026 as growth hits 55%*. https://www.techinsights.com/blog/global-cloud-market-q3-2026-growth
