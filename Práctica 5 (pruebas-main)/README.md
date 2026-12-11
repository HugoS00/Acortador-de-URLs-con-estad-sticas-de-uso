# Práctica 5: Virtualización en el Cómputo en la Nube

**Instituto Politécnico Nacional · Escuela Superior de Cómputo**

| | |
|---|---|
| Carrera | Ingeniería en Sistemas Computacionales |
| Academia / Unidad de aprendizaje | Sistemas Distribuidos |
| Equipo | 11 |
| Alumnos | Ángel Pérez Alejandro<br>Santos Garduño Hugo<br>Peña Reyes Óscar Yishaq |
| Grupo | 7CV1 |
| Plan de estudios | 2020 |
| Fecha | 7/12/2026 |
| Profesor | Ojeda Santillán Rodrigo |

## Contenido del repositorio

- `README.md`: este reporte.
- [`evidencias/`](evidencias): capturas de pantalla de las actividades 1, 2 y 3.
- [`codigos/`](codigos): código fuente usado en la práctica.
  - [`codigos/actividad2/parteA`](codigos/actividad2/parteA): página personalizada con nginx y el «Hola Mundo» en Go con Dockerfile de una etapa y multi-stage.
  - [`codigos/actividad2/parteB`](codigos/actividad2/parteB): aplicación Flask + PostgreSQL con Docker Compose.
  - [`codigos/actividad3`](codigos/actividad3): configuración de Kind y YAML del Deployment y el Service de Kubernetes.

## Índice

- [1. Introducción y objetivos](#1-introducción-y-objetivos)
  - [1.1 Entorno de trabajo](#11-entorno-de-trabajo)
- [2. Actividad 1 – Creación y administración de máquinas virtuales](#2-actividad-1--creación-y-administración-de-máquinas-virtuales)
  - [2.1 Creación de la máquina virtual](#21-creación-de-la-máquina-virtual)
  - [2.2 Instalación de Ubuntu Server 24.04 LTS](#22-instalación-de-ubuntu-server-2404-lts)
  - [2.3 Snapshots](#23-snapshots)
  - [2.4 Modificación de recursos](#24-modificación-de-recursos)
  - [2.5 Exportación OVA](#25-exportación-ova)
  - [2.6 Preguntas de reflexión](#26-preguntas-de-reflexión)
- [3. Actividad 2 – Contenedores: de Dockerfile a despliegue](#3-actividad-2--contenedores-de-dockerfile-a-despliegue)
  - [3.1 Parte A – Docker básico](#31-parte-a--docker-básico)
  - [3.2 Parte B – Aplicación multi-contenedor con Docker Compose](#32-parte-b--aplicación-multi-contenedor-con-docker-compose)
  - [3.3 Código fuente de la Actividad 2](#33-código-fuente-de-la-actividad-2)
  - [3.4 Preguntas de reflexión](#34-preguntas-de-reflexión)
- [4. Actividad 3 – Orquestación con Kubernetes](#4-actividad-3--orquestación-con-kubernetes)
  - [4.1 Clúster local con Kind](#41-clúster-local-con-kind)
  - [4.2 Deployment y Service](#42-deployment-y-service)
  - [4.3 Escalado](#43-escalado)
  - [4.4 Recuperación ante fallas](#44-recuperación-ante-fallas)
  - [4.5 Rolling update y rollback](#45-rolling-update-y-rollback)
  - [4.6 Archivos YAML](#46-archivos-yaml)
  - [4.7 Preguntas de reflexión](#47-preguntas-de-reflexión)
- [5. Actividad 4 – Análisis comparativo](#5-actividad-4--análisis-comparativo)
  - [5.1 Comparativa de tecnologías de virtualización](#51-comparativa-de-tecnologías-de-virtualización)
  - [5.2 Impacto Broadcom-VMware](#52-impacto-broadcom-vmware)
  - [5.3 Preguntas de análisis](#53-preguntas-de-análisis)
- [6. Actividad 5 – Ensayo: El futuro de la virtualización: de las máquinas virtuales a los microsegundos](#6-actividad-5--ensayo-el-futuro-de-la-virtualización-de-las-máquinas-virtuales-a-los-microsegundos)
- [7. Conclusiones](#7-conclusiones)
- [8. Referencias](#8-referencias)

# 1. Introducción y objetivos

La virtualización es la base del cómputo en la nube: permite que un mismo servidor físico se reparta entre muchos sistemas aislados y que esos recursos se creen, muevan o destruyan por software. En esta práctica se recorrieron los tres niveles que hoy conviven en los centros de datos: la **máquina virtual** con un hipervisor, el **contenedor** que comparte el kernel del anfitrión y el **orquestador** que administra muchos contenedores como un solo sistema. Además, se analizaron las tendencias que están cambiando el mercado, como las microVMs, WebAssembly y el confidential computing, y el efecto de la compra de VMware por parte de Broadcom.

**Objetivo general.** Comprender y aplicar las tecnologías de virtualización que sustentan el cómputo en la nube, desde hipervisores hasta contenedores y orquestación.

**Objetivos específicos:**

> • Crear y administrar una máquina virtual con un hipervisor Tipo 2 (VirtualBox): snapshots, cambio de recursos y exportación OVA.
>
> • Construir imágenes de contenedores con Docker, incluida una imagen multi-stage, y una aplicación de dos servicios con Docker Compose.
>
> • Desplegar una aplicación en un clúster local de Kubernetes y comprobar escalado, recuperación ante fallas, rolling update y rollback.
>
> • Comparar VMs, contenedores, microVMs, WebAssembly y unikernels, y analizar el caso Broadcom-VMware.
>
> • Relacionar las tendencias de virtualización con el contexto de México y el perfil del ingeniero del IPN.

## 1.1 Entorno de trabajo

Todas las actividades se realizaron en una laptop personal. Antes de empezar se activó la opción **Virtualization Technology (VT-x)** en el BIOS de la HP (pestaña *Advanced → System Options*), porque venía deshabilitada y sin ella VirtualBox no puede ejecutar máquinas de 64 bits ni Docker Desktop puede usar WSL 2.

| **Elemento**          | **Valor**                                                             |
|-----------------------|-----------------------------------------------------------------------|
| **Equipo anfitrión**  | Laptop HP, Intel Core i5-6200U (2 núcleos, 4 hilos), 8 GB de RAM, SSD |
| **Sistema operativo** | Windows 11 (64 bits)                                                  |
| **Hipervisor Tipo 2** | Oracle VirtualBox 7.2.22                                              |
| **Sistema huésped**   | Ubuntu Server 24.04.5 LTS (kernel 6.8.0-155)                          |
| **Contenedores**      | Docker Desktop con WSL 2: Docker 29.10.1 y Docker Compose v5.0.1      |
| **Kubernetes**        | Kind (clúster de un nodo) con Kubernetes v1.37.0 y kubectl            |

*Tabla 1. Hardware y software utilizados.*

# 2. Actividad 1 – Creación y administración de máquinas virtuales

## 2.1 Creación de la máquina virtual

Se instaló VirtualBox 7.2.22 y se creó la máquina virtual **Practica5** con la imagen ubuntu-24.04.5-live-server-amd64.iso. Se marcó la opción de omitir la instalación desatendida para instalar el sistema paso a paso. Los recursos asignados fueron los que pide la práctica: **2 vCPUs, 2 GB de RAM, disco de 20 GB reservado dinámicamente y adaptador de red en NAT**.

![Captura 1.1](evidencias/Captura_1.1.png)

*Captura 1.1 – Versión de VirtualBox instalada (7.2.22).*

![Captura 1.2](evidencias/Captura_1.2.png)

*Captura 1.2 – Asistente de nueva máquina virtual: nombre Practica5 e imagen ISO de Ubuntu Server 24.04.5.*

![Captura 1.3](evidencias/Captura_1.3.png)

*Captura 1.3 – Resumen del asistente: 2048 MB de memoria, 2 procesadores y disco de 20 GB.*

![Captura 1.4](evidencias/Captura_1.4.png)

*Captura 1.4 – Detalles de la VM: disco Practica5.vdi de 20 GB y adaptador 1 en modo NAT.*

*Observación:* en los detalles la etiqueta del sistema operativo aparece como «Ubuntu 24.10». Es solo el tipo que VirtualBox asignó al crear la VM; el sistema que se instaló es Ubuntu 24.04.5 LTS, como se comprueba más adelante con lsb_release -a.

## 2.2 Instalación de Ubuntu Server 24.04 LTS

La instalación se hizo con el instalador de texto (Subiquity). La red se dejó con DHCP, que tomó la dirección **10.0.2.15/24** de la red NAT de VirtualBox. En el almacenamiento se usó el disco completo con LVM y **sin cifrado LUKS**, para que la VM arranque sin pedir contraseña y los snapshots y la exportación sean más simples. También se instaló el servidor OpenSSH.

![Captura 1.5](evidencias/Captura_1.5.png)

*Captura 1.5 – Resumen del almacenamiento: partición /boot y volumen lógico de 10 GB montado en / dentro del grupo LVM ubuntu-vg.*

![Captura 1.6](evidencias/Captura_1.6.png)

*Captura 1.6 – Instalación del sistema en curso (copia de archivos, kernel y gestor de arranque).*

![Captura 1.7](evidencias/Captura_1.7.png)

*Captura 1.7 – Instalación terminada, con la opción «Reiniciar ahora».*

![Captura 1.8](evidencias/Captura_1.8.png)

*Captura 1.8 – Primer inicio de sesión: Ubuntu 24.04.5 LTS con la IP 10.0.2.15 en la interfaz enp0s3.*

![Captura 1.9](evidencias/Captura_1.9.png)

*Captura 1.9 – Comprobación del sistema con lsb_release -a y hostnamectl (virtualización: oracle).*

## 2.3 Snapshots

Con la VM apagada se tomó la instantánea **Inicial**. Después se instaló nginx (sudo apt install nginx -y), se comprobó que respondía en el puerto 80 y se tomó la segunda instantánea, **con nginx**. Finalmente se restauró la instantánea Inicial, sin guardar el estado actual, y se verificó que nginx ya no existía.

![Captura 1.10](evidencias/Captura_1.10.png)

*Captura 1.10 – Instantánea «Inicial» tomada con Ubuntu recién instalado.*

![Captura 1.11](evidencias/Captura_1.11.png)

*Captura 1.11 – nginx instalado y activo: systemctl is-active devuelve «active» y curl recibe HTTP/1.1 200 OK (nginx/1.24.0).*

![Captura 1.12](evidencias/Captura_1.12.png)

*Captura 1.12 – Segunda instantánea «con nginx», que depende de «Inicial».*

![Captura 1.13](evidencias/Captura_1.13.png)

*Captura 1.13 – Después de restaurar: el estado actual vuelve a depender de «Inicial».*

![Captura 1.14](evidencias/Captura_1.14.png)

*Captura 1.14 – Tras la restauración, el servicio nginx no existe y el puerto 80 rechaza la conexión.*

**Observación.** El snapshot no copia el disco completo: VirtualBox congela el disco base y guarda los cambios posteriores en un archivo diferencial. Por eso tomarlo fue casi instantáneo y restaurarlo descartó todo lo que se instaló después, incluido nginx.

## 2.4 Modificación de recursos

Con la VM **encendida** se abrió la configuración del sistema: el control de memoria base aparece deshabilitado y VirtualBox no permite cambiarlo. Con la VM **apagada** se subió la memoria de 2048 MB a 3072 MB y, al arrancar, free -h mostró unos 2.9 GiB disponibles para el sistema (el resto lo reserva el kernel) y nproc siguió reportando 2 procesadores.

![Captura 1.15](evidencias/Captura_1.15.png)

*Captura 1.15 – VM en ejecución: el control de memoria base está bloqueado.*

![Captura 1.16](evidencias/Captura_1.16.png)

*Captura 1.16 – VM apagada: la memoria base se cambia a 3072 MB.*

![Captura 1.17](evidencias/Captura_1.17.png)

*Captura 1.17 – Dentro de Ubuntu, free -h muestra el nuevo total de memoria y nproc indica 2 procesadores.*

| **Se puede cambiar en Ejecución**                                                                                     | **Requiere apagar la VM**                                              |
|-----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| Conectar o desconectar el cable de red virtual y cambiar el tipo de conexión del adaptador (NAT, puente, red interna) | Memoria RAM base                                                       |
| Carpetas compartidas, portapapeles y arrastrar y soltar                                                               | Número de procesadores (salvo con CPU hot-plug habilitado de antemano) |
| Dispositivos USB y medios ópticos (montar o expulsar una ISO)                                                         | Chipset, firmware (BIOS/EFI) y orden de arranque                       |
| Grabación de pantalla y escritorio remoto                                                                             | Controladores y discos (agregar o cambiar el tipo de controlador)      |

*Tabla 2. Cambios en caliente y cambios que requieren apagar la VM en VirtualBox.*

## 2.5 Exportación OVA

Con la VM apagada se exportó desde *Archivo → Exportar servicio virtualizado*, en formato **OVF 2.0**, con archivo de manifiesto e incluyendo solo las direcciones MAC de adaptadores NAT. El resultado fue Practica5.ova de **2.17 GB**: aunque el disco virtual mide 20 GB, el OVA solo guarda los bloques usados y los comprime.

![Captura 1.18](evidencias/Captura_1.18.png)

*Captura 1.18 – Configuración de la exportación: formato Open Virtualization Format 2.0 y archivo de manifiesto.*

![Captura 1.19](evidencias/Captura_1.19.png)

*Captura 1.19 – Archivo Practica5.ova generado, de 2.17 GB.*

**¿Qué contiene un OVA?** Es un único archivo TAR que empaqueta el estándar OVF de la DMTF: un descriptor .ovf en XML con el hardware virtual (CPUs, memoria, red, controladores y discos), las imágenes de disco (normalmente .vmdk comprimido) y un manifiesto .mf con los hashes SHA de cada archivo para verificar su integridad. Es útil para la portabilidad porque OVF es un formato abierto: el mismo archivo se puede importar en VirtualBox, VMware, Proxmox o en servicios de importación de VMs de la nube, sin depender del formato propio de un hipervisor.

## 2.6 Preguntas de reflexión

**a) ¿Qué diferencia hay entre NAT y Bridge? ¿Cuándo usar cada uno?**

En **NAT** la VM queda detrás de un router virtual de VirtualBox: recibe una IP privada (en la práctica, 10.0.2.15) y sale a internet a través de la IP del anfitrión, pero los demás equipos de la red no pueden iniciar conexiones hacia ella si no se configura reenvío de puertos. En **Bridge** la tarjeta virtual se conecta directamente a la red física, la VM recibe una IP del mismo router que la laptop y se comporta como un equipo más de la red.

Usaría NAT para laboratorio, para instalar paquetes o cuando la laptop cambia de red, porque aísla la VM y funciona en cualquier red, incluso en las de la escuela. Usaría Bridge cuando otras máquinas deben acceder a la VM, por ejemplo un servidor web de prueba para el equipo o los nodos de un sistema distribuido repartidos entre varias computadoras, sabiendo que la VM queda expuesta y que algunas redes Wi-Fi bloquean este modo.

**b) Disco dinámico vs. disco de tamaño fijo**

El **disco dinámico** solo ocupa en el anfitrión lo que realmente se ha escrito y crece conforme se usa: la VM de la práctica tiene 20 GB declarados, pero su exportación comprimida midió apenas 2.17 GB. Esto ahorra espacio, la VM se crea al instante y es más fácil de copiar. El **disco fijo** reserva los 20 GB desde el principio y tiene **mejor rendimiento**, porque las escrituras no tienen que esperar a que el archivo crezca ni actualizar la tabla de bloques, y el archivo queda contiguo, con menos fragmentación. Por eso se recomienda el fijo para bases de datos o servidores con mucha escritura, y el dinámico para desarrollo y pruebas.

**c) ¿Por qué la nube no usa VirtualBox o VMware Workstation? ¿Qué hipervisor usa cada proveedor?**

VirtualBox y Workstation son hipervisores Tipo 2: corren como aplicación sobre un sistema operativo anfitrión, lo que añade una capa de sobrecarga y hace que una actualización o falla de ese sistema afecte a todas las VMs. Además, no están diseñados para operar millones de VMs de muchos clientes con aislamiento fuerte, APIs de automatización, migración en vivo ni administración centralizada. Los proveedores usan hipervisores Tipo 1 adaptados:

> • **AWS:** el *Nitro Hypervisor*, un hipervisor mínimo basado en KVM que delega red, almacenamiento y seguridad a tarjetas Nitro dedicadas; las instancias más antiguas usaban Xen (Amazon Web Services, 2024).
>
> • **Microsoft Azure:** un hipervisor propio derivado de **Hyper-V**, modificado para la escala de la nube.
>
> • **Google Cloud:** **KVM** con un monitor de máquina virtual propio y endurecido.

# 3. Actividad 2 – Contenedores: de Dockerfile a despliegue

## 3.1 Parte A – Docker básico

Se instaló Docker Desktop con el motor WSL 2. Para que no consumiera toda la memoria de la laptop, se limitó la máquina de WSL a 3 GB y 2 procesadores con el archivo .wslconfig. La instalación se verificó con docker --version y docker compose version.

![Captura 2.1](evidencias/Captura_2.1.png)

*Captura 2.1 – Docker 29.10.1 y Docker Compose v5.0.1 instalados.*

**Primer contenedor.** Con docker run -d -p 8080:80 --name mi-nginx nginx:alpine Docker descargó la imagen, creó el contenedor y publicó su puerto 80 en el 8080 del anfitrión.

![Captura 2.2](evidencias/Captura_2.2.png)

*Captura 2.2 – Contenedor mi-nginx respondiendo en http://localhost:8080; curl recibe HTTP/1.1 200 OK.*

**Imagen propia.** En parteA/mi-web se creó un index.html personalizado y un Dockerfile que parte de nginx:alpine y copia la página al directorio que sirve nginx. La imagen se construyó con docker build -t mi-web:v1 . y se ejecutó en el puerto 8081.

![Captura 2.3](evidencias/Captura_2.3.png)

*Captura 2.3 – Construcción de la imagen mi-web:v1.*

![Captura 2.4](evidencias/Captura_2.4.png)

*Captura 2.4 – Página personalizada servida desde el contenedor mi-web en http://localhost:8081.*

**Multi-stage build.** En parteA/multistage se escribió un servidor «Hola Mundo» en Go y dos Dockerfiles: uno de una sola etapa basado en golang:1.23, y uno de dos etapas que compila en golang:1.23-alpine y copia solo el binario estático a gcr.io/distroless/static-debian12, ejecutándolo con el usuario nonroot.

![Captura 2.5](evidencias/Captura_2.5.png)

*Captura 2.5 – Comparación de tamaños con docker images: 13.5 MB con multi-stage frente a 1.34 GB con una sola etapa.*

| **Imagen**                          | **Espacio en disco** | **Tamaño del contenido** |
|-------------------------------------|----------------------|--------------------------|
| **hola-go:unaetapa (golang:1.23)**  | 1.34 GB              | 325 MB                   |
| **hola-go:multistage (distroless)** | 13.5 MB              | 2.93 MB                  |
| **Reducción**                       | ≈ 99 %               | ≈ 99 %                   |

*Tabla 3. Tamaño de la imagen con y sin multi-stage build.*

![Captura 2.6](evidencias/Captura_2.6.png)

*Captura 2.6 – Contenedor hola-go (imagen multi-stage) respondiendo en el puerto 8082.*

**Inspección y limpieza.** Se usaron docker inspect, docker logs y docker stats. El formato {{.NetworkSettings.IPAddress}} devolvió un error porque en Docker 29 ese campo ya no existe en el nivel superior; la IP ahora se consulta en .NetworkSettings.Networks. Los logs de mi-web muestran el arranque de nginx y las peticiones del navegador, y docker stats mostró que cada contenedor usaba entre 1.4 y 3.4 MiB de memoria. Al final, docker system prune -a eliminó contenedores, redes e imágenes y recuperó 1.926 GB.

![Captura 2.7](evidencias/Captura_2.7.png)

*Captura 2.7 – docker inspect y docker logs del contenedor mi-web.*

![Captura 2.8](evidencias/Captura_2.8.png)

*Captura 2.8 – docker stats --no-stream: consumo de CPU, memoria y red de los tres contenedores.*

![Captura 2.9](evidencias/Captura_2.9.png)

*Captura 2.9 – docker system prune -a: 1.926 GB recuperados y listas de contenedores e imágenes vacías.*

## 3.2 Parte B – Aplicación multi-contenedor con Docker Compose

Se desarrolló un **contador de visitas**: una aplicación **Flask** que, en cada visita, inserta un registro en **PostgreSQL 16** y muestra el total y las últimas cinco visitas leídas de la base de datos. El archivo docker-compose.yml define los servicios web y db la base tiene un *healthcheck* con pg_isready y la aplicación espera a que esté sana antes de arrancar. Los datos se guardan en el volumen datos-postgres.

![Captura 2.10](evidencias/Captura_2.10.png)

*Captura 2.10 – docker compose up -d --build: se construye la imagen web, se crean la red parteb_default, el volumen y los dos contenedores.*

![Captura 2.11](evidencias/Captura_2.11.png)

*Captura 2.11 – docker compose ps: la base de datos en estado healthy y la aplicación publicada en el puerto 5000.*

![Captura 2.12](evidencias/Captura_2.12.png)

*Captura 2.12 – La aplicación en http://localhost:5000 muestra 5 visitas leídas de PostgreSQL.*

**Comunicación entre contenedores.** Desde el contenedor web se resolvió el nombre db y se obtuvo **172.18.0.2**. docker network inspect parteb_default muestra a practica5-db (172.18.0.2) y practica5-web (172.18.0.3) en la misma red. La aplicación nunca usa una IP, se conecta al host db y el DNS interno de Docker lo traduce.

![Captura 2.13](evidencias/Captura_2.13.png)

*Captura 2.13 – Resolución del nombre db desde el contenedor web y redes de Docker.*

![Captura 2.14](evidencias/Captura_2.14.png)

*Captura 2.14 – docker network inspect parteb_default: los dos contenedores con sus IPs en la subred 172.18.0.0/16.*

![Captura 2.15](evidencias/Captura_2.15.png)

*Captura 2.15 – Más visitas registradas: el contador llega a 8.*

![Captura 2.16](evidencias/Captura_2.16.png)

*Captura 2.16 – docker compose down y up: se eliminan y recrean contenedores y red, pero el volumen datos-postgres se conserva.*

## 3.3 Código fuente de la Actividad 2

- [`parteA/mi-web/Dockerfile`](codigos/actividad2/parteA/mi-web/Dockerfile)

- [`parteA/multistage/main.go`](codigos/actividad2/parteA/multistage/main.go)

- [`parteA/multistage/Dockerfile.unaetapa`](codigos/actividad2/parteA/multistage/Dockerfile.unaetapa) (sin multi-stage)

- [`parteA/multistage/Dockerfile`](codigos/actividad2/parteA/multistage/Dockerfile) (multi-stage)

- [`parteB/docker-compose.yml`](codigos/actividad2/parteB/docker-compose.yml)

- [`parteB/app/Dockerfile`](codigos/actividad2/parteB/app/Dockerfile)

- [`parteB/app/requirements.txt`](codigos/actividad2/parteB/app/requirements.txt)

- [`parteB/app/app.py`](codigos/actividad2/parteB/app/app.py)

El archivo index.html de la parte A y todo el código anterior se entregan también en el archivo .zip de la práctica.

## 3.4 Preguntas de reflexión

**a) Ventaja de seguridad de Podman rootless y el daemon root de Docker**

Docker funciona con un daemon (dockerd) que, en su configuración por defecto, corre con privilegios de **root**, y los contenedores son procesos hijos de ese daemon. Cualquier usuario que pueda hablar con el socket de Docker tiene en la práctica acceso de root al anfitrión: por ejemplo, puede montar / del host dentro de un contenedor. Además, si un atacante logra escapar de un contenedor, aterriza con los privilegios del daemon.

Podman no tiene daemon: cada contenedor es un proceso hijo del usuario que lo lanzó. En modo **rootless** usa *user namespaces*: el root dentro del contenedor se mapea a un UID sin privilegios en el anfitrión. Un escape solo obtiene los permisos de ese usuario normal, lo que reduce mucho el impacto. Docker también ofrece un modo rootless, pero no es el predeterminado.

**b) Imágenes multi-stage y distroless**

Una imagen multi-stage separa la etapa de construcción de la de ejecución. La imagen final no lleva compilador, gestor de paquetes, código fuente ni herramientas de depuración, solo el binario. Es **más eficiente** porque pesa mucho menos (en la práctica, de 1.34 GB a 13.5 MB), se descarga y despliega más rápido y escala mejor; y es **más segura** porque tiene menos paquetes con vulnerabilidades conocidas y menos herramientas que un atacante pueda aprovechar.

Las imágenes **distroless** de Google contienen únicamente la aplicación y sus dependencias de ejecución (certificados, zona horaria y, en algunas variantes, la biblioteca de C), sin shell ni gestor de paquetes. Google las recomienda porque reducen la superficie de ataque, generan menos ruido en los escáneres de vulnerabilidades y traen el usuario nonroot para no ejecutar como root, que fue lo que se usó en el Dockerfile multi-stage.

**c) Comunicación entre contenedores en Docker Compose**

Compose crea una red *bridge* propia del proyecto (aquí parteb_default) y conecta a ella todos los servicios. Docker incluye un **servidor DNS interno** (en la dirección 127.0.0.11 de cada contenedor) que resuelve el nombre de cada servicio a la IP actual de su contenedor: por eso db se resolvió a 172.18.0.2. La aplicación se configura con el nombre del servicio, no con una IP, y sigue funcionando aunque los contenedores se recreen y cambien de dirección. Los puertos internos, como el 5432 de PostgreSQL, son accesibles dentro de la red sin publicarse en el anfitrión.

# 4. Actividad 3 – Orquestación con Kubernetes

## 4.1 Clúster local con Kind

Como la práctica se hizo en Windows, se eligió **Kind**, que crea los nodos de Kubernetes como contenedores de Docker (k3s solo funciona en Linux). El clúster practica5 se creó con kind create cluster --config kind-config.yaml; esa configuración publica el puerto 30080 del nodo en el 30080 de Windows para poder abrir el Service NodePort desde el navegador.

![Captura 3.1](evidencias/Captura_3.1.png)

*Captura 3.1 – kubectl get nodes: el nodo practica5-control-plane en estado Ready con Kubernetes v1.37.0.*

## 4.2 Deployment y Service

El Deployment mi-app despliega nginx:1.25-alpine con **2 réplicas**, con *readinessProbe* y límites de recursos. El Service mi-app-svc es de tipo **NodePort** y envía el tráfico del puerto 30080 a los pods con la etiqueta app: mi-app.

![Captura 3.2](evidencias/Captura_3.2.png)

*Captura 3.2 – kubectl apply del Deployment: los dos pods pasan de ContainerCreating a Running.*

![Captura 3.3](evidencias/Captura_3.3.png)

*Captura 3.3 – kubectl get services: mi-app-svc de tipo NodePort en 80:30080/TCP.*

![Captura 3.4](evidencias/Captura_3.4.png)

*Captura 3.4 – La aplicación expuesta en http://localhost:30080.*

## 4.3 Escalado

Con kubectl scale deployment mi-app --replicas=5 Kubernetes creó tres pods nuevos, que pasaron de Pending a Running en menos de 30 segundos, cada uno con su propia IP en la red de pods 10.244.0.0/16. Como el clúster tiene un solo nodo, todos se programaron en practica5-control-plane; en un clúster de varios nodos el planificador los repartiría según los recursos disponibles. Al escalar a 1 réplica, cuatro pods pasaron a **Terminating** y quedó solo uno.

![Captura 3.5](evidencias/Captura_3.5.png)

*Captura 3.5 – Escalado a 5 réplicas: kubectl get pods -o wide muestra los pods, sus IPs y el nodo.*

![Captura 3.6](evidencias/Captura_3.6.png)

*Captura 3.6 – Escalado a 1 réplica: cuatro pods en Terminating y, después, un solo pod en ejecución.*

## 4.4 Recuperación ante fallas

Con 3 réplicas se borró un pod a mano mientras una segunda terminal observaba con kubectl get pods -w. El controlador detectó que había 2 pods en lugar de 3 y creó uno nuevo de inmediato. Con Measure-Command se midió el tiempo desde el borrado hasta que el pod nuevo estuvo listo (*Ready*): **5.16 segundos**.

![Captura 3.7](evidencias/Captura_3.7.png)

*Captura 3.7 – Recuperación ante fallas: el pod borrado termina y el nuevo pasa de Pending a Running; tiempo medido de 5.16 s.*

## 4.5 Rolling update y rollback

Se verificó que la versión inicial era nginx 1.25.5. Después se cambió la imagen del Deployment a nginx:1.27-alpine y se aplicó. Con la estrategia maxSurge: 1 y maxUnavailable: 0, Kubernetes creó un pod nuevo, esperó a que estuviera listo y solo entonces terminó uno viejo, por lo que el servicio nunca se quedó sin réplicas. Al primer intento el archivo no se había guardado con el cambio y el despliegue no se modificó; al aplicarlo de nuevo con la versión correcta se observó la actualización gradual.

![Captura 3.8](evidencias/Captura_3.8.png)

*Captura 3.8 – Versión inicial: imagen nginx:1.25-alpine y encabezado Server: nginx/1.25.5.*

![Captura 3.9](evidencias/Captura_3.9.png)

*Captura 3.9 – kubectl rollout status: actualización gradual de las réplicas hasta «successfully rolled out».*

![Captura 3.10](evidencias/Captura_3.10.png)

*Captura 3.10 – Después de la actualización: nginx:1.27-alpine, Server: nginx/1.27.5 e historial con dos revisiones.*

Con kubectl rollout undo deployment mi-app se volvió a la revisión anterior y el servidor respondió otra vez con nginx 1.25.5. En el historial ambas revisiones muestran la misma causa de cambio porque la anotación change-cause se aplicó antes de que el primer intento de actualización creara la nueva revisión. Al terminar, el clúster se eliminó con kind delete cluster --name practica5.

![Captura 3.11](evidencias/Captura_3.11.png)

*Captura 3.11 – Rollback: la imagen regresa a nginx:1.25-alpine.*

![Captura 3.12](evidencias/Captura_3.12.png)

*Captura 3.12 – Eliminación del clúster practica5.*

## 4.6 Archivos YAML

- [`kind-config.yaml`](codigos/actividad3/kind-config.yaml)

- [`deployment.yaml`](codigos/actividad3/deployment.yaml)

- [`service.yaml`](codigos/actividad3/service.yaml)

## 4.7 Preguntas de reflexión

**a) Diferencia entre Pod y contenedor**

Un contenedor es un proceso aislado con su imagen. Un **Pod** es la unidad mínima que Kubernetes programa: uno o más contenedores que comparten la misma IP y espacio de red (se hablan por localhost), los mismos volúmenes y el mismo ciclo de vida, y que siempre se ejecutan juntos en el mismo nodo. Kubernetes trabaja con Pods y no con contenedores sueltos porque muchas aplicaciones necesitan procesos auxiliares muy acoplados, como un *sidecar* de logs o un proxy, que deben vivir y morir con el contenedor principal. El Pod también le da a Kubernetes una abstracción independiente del motor de contenedores (containerd, CRI-O) y una IP por unidad, lo que simplifica la red.

**b) ¿Qué hace un Deployment que un Pod solo no puede hacer?**

> • **Mantener el número de réplicas (autorreparación):** si un Pod muere, el Deployment, a través de su ReplicaSet, crea otro; un Pod suelto borrado no vuelve. En la práctica la recuperación tomó 5.16 s.
>
> • **Escalar:** cambiar de 2 a 5 o a 1 réplicas con un solo comando o con un autoescalador.
>
> • **Actualizar sin interrupción (rolling update):** reemplaza los Pods de forma gradual según maxSurge y maxUnavailable.
>
> • **Historial y rollback:** guarda revisiones y permite volver a la anterior con kubectl rollout undo.
>
> • **Configuración declarativa:** el estado deseado vive en un YAML versionable y Kubernetes trabaja continuamente para cumplirlo.

**c) AKS gratuito, EKS a \$72/mes y la alternativa de Oracle**

**EKS** cobra \$0.10 por clúster por hora (unos \$73 al mes) por un plano de control dedicado a cada clúster, replicado en tres zonas de disponibilidad y con acuerdo de nivel de servicio (Amazon Web Services, 2026). **AKS** tiene un nivel *Free* en el que el plano de control no se cobra y solo se pagan los nodos, pero sin SLA financiero y pensado para clústeres pequeños; quien necesita SLA paga el nivel *Standard* (Microsoft, 2026a). Es una decisión comercial: Microsoft absorbe el costo del plano de control para atraer cargas a Azure y gana con las VMs de los nodos, mientras que AWS cobra el plano de control como un servicio dedicado.

**Oracle Cloud** ofrece los **Basic Clusters de OKE** sin costo por el plano de control (Oracle, 2026a). Combinados con los recursos Always Free de Ampere A1, permiten tener un clúster de Kubernetes gestionado pequeño sin pagar.

# 5. Actividad 4 – Análisis comparativo

## 5.1 Comparativa de tecnologías de virtualización

| **Criterio**             | **VM tradicional**                                                   | **Contenedor**                                        | **MicroVM**                                              | **WebAssembly**                                                 | **Unikernel**                                                 |
|--------------------------|----------------------------------------------------------------------|-------------------------------------------------------|----------------------------------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------|
| **Tiempo de arranque**   | Decenas de segundos a minutos                                        | Milisegundos a pocos segundos                         | ≈ 125 ms (Firecracker)                                   | Microsegundos a pocos ms                                        | Decenas de ms                                                 |
| **Tamaño típico**        | GB (SO completo; OVA de la práctica: 2.17 GB)                        | MB a cientos de MB (13.5 MB a 1.34 GB en la práctica) | Decenas de MB; \< 5 MiB de sobrecarga por VM             | KB a pocos MB                                                   | KB a pocos MB                                                 |
| **Nivel de aislamiento** | Muy alto: kernel propio y virtualización por hardware                | Medio: comparte el kernel (namespaces y cgroups)      | Alto: kernel propio sobre KVM con superficie mínima      | Alto, por software: sandbox de memoria y capacidades WASI       | Alto: una VM con una sola aplicación                          |
| **Ejemplo de producto**  | VMware ESXi, KVM/Proxmox VE, Hyper-V, VirtualBox                     | Docker, Podman, containerd, CRI-O                     | AWS Firecracker, Kata Containers, Cloud Hypervisor       | Wasmtime, WasmEdge, Fermyon Spin, SpinKube                      | Unikraft, MirageOS, Nanos                                     |
| **Caso de uso ideal**    | Aplicaciones legacy, otro SO, multi-inquilino con aislamiento fuerte | Microservicios, APIs web, CI/CD                       | Serverless multi-inquilino, ejecutar código no confiable | Funciones en el edge, plugins, serverless de baja latencia, IoT | Funciones de red y servicios especializados de alta seguridad |
| **Madurez (1-5)**        | 5                                                                    | 5                                                     | 4                                                        | 3                                                               | 2                                                             |

*Tabla 4. Comparativa de tecnologías de virtualización.*

Fuentes de los datos: Firecracker según Amazon Web Services (2018) y Agache et al. (2020); tamaños de VM y contenedor medidos en esta práctica. La madurez es una valoración propia basada en la adopción en producción.

## 5.2 Impacto Broadcom-VMware

| **Pregunta**                                                                         | **Respuesta**                                                                                                                                                                                                                                                                                                    |
|--------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **¿Cuánto pagó Broadcom por VMware?**                                                | Unos US\$69 mil millones. La compra se anunció en mayo de 2022 (≈ \$61 mil millones más deuda) y se cerró el 22 de noviembre de 2023 (DatacenterDynamics, 2023).                                                                                                                                                 |
| **¿Qué porcentaje promedio de incremento en precio reportan los clientes?**          | La cifra de referencia de la práctica es un promedio de ≈ 150 %. Los reportes varían mucho: alzas de 100 % a 300 % son comunes y hay casos de más de 1,000 %. Una encuesta de CloudBolt de enero de 2026 encontró que la mayoría tuvo aumentos de 25 % a 49 % y solo 14 % superó el 100 % (Network World, 2026). |
| **¿Qué alternativa open-source ganó 56 de 57 benchmarks contra ESXi?**               | Proxmox VE (basado en KVM), en pruebas de almacenamiento NVMe/TCP de Blockbridge: casi 50 % más IOPS, más de 30 % menos latencia y 38 % más ancho de banda.                                                                                                                                                      |
| **¿Qué predicción hizo Gartner sobre la pérdida de carga de trabajo de VMware?**     | Que para 2028 más de 35 % de las cargas que hoy corren en VMware estarán en otra plataforma (Julia Palmer, Gartner, septiembre de 2025, citada por The Register, 2025a).                                                                                                                                         |
| **¿Qué país/agencia demandó exitosamente a Broadcom por aumentos excesivos?**        | Países Bajos: Rijkswaterstaat, del Ministerio de Infraestructura y Gestión del Agua. En junio de 2025 el Tribunal de Distrito de La Haya ordenó a Broadcom seguir dando soporte al menos dos años mientras migra; su costo anual iba a subir 85 %, de €2.14 a €3.97 millones (The Register, 2025b).              |
| **Si fueras CTO de una empresa mexicana mediana con 50 VMs en VMware, ¿qué harías?** | Ver la justificación debajo de la tabla.                                                                                                                                                                                                                                                                         |

*Tabla 5. Impacto de la adquisición de VMware por Broadcom.*

**Decisión como CTO.** No renovaría a ciegas ni migraría todo de golpe. Primero haría un inventario de las 50 VMs y las clasificaría por criticidad y dependencias. Negociaría una renovación corta (uno o dos años) solo de lo indispensable, para ganar tiempo sin firmar un compromiso largo. En paralelo montaría un piloto de **Proxmox VE** en tres nodos con almacenamiento compartido y Proxmox Backup Server, y migraría primero las VMs de desarrollo y pruebas con el importador de ESXi que trae Proxmox. Las aplicaciones que se puedan contenerizar irían a Kubernetes, y las que necesiten elasticidad podrían ir a una región de nube en Querétaro. Lo justifico porque para 50 VMs el costo de suscripción de Proxmox es una fracción del de VMware, el hipervisor (KVM) es el mismo que usan las grandes nubes y su rendimiento está probado, y la migración por fases limita el riesgo. La condición es invertir en capacitar al equipo, que es el costo real del cambio.

## 5.3 Preguntas de análisis

**a) ¿Por qué Kubernetes desplazó a Docker Swarm?**

**Razones técnicas:**

> • **Extensibilidad:** con Custom Resource Definitions y operadores, Kubernetes se convirtió en una plataforma para construir plataformas; Swarm tiene un modelo cerrado.
>
> • **Programación y escalado más ricos:** requests y limits, afinidad, *taints* y *tolerations*, autoescalado horizontal y vertical, y autoescalado de nodos.
>
> • **Despliegues más controlados:** rolling updates configurables, historial de revisiones y rollback, y sondas de salud (*readiness* y *liveness*), como se vio en la Actividad 3.
>
> • **Interfaces estándar:** CRI para el motor de contenedores, CNI para la red y CSI para el almacenamiento, además de RBAC y Network Policies para la seguridad.

**Razones de ecosistema:**

> • **Gobernanza neutral:** Google donó Kubernetes a la CNCF; ningún proveedor lo controla, a diferencia de Swarm, que dependía de Docker Inc.
>
> • **Todas las nubes lo ofrecen gestionado** (EKS, AKS, GKE, OKE) y alrededor creció un ecosistema enorme: Helm, Prometheus, Argo CD, Istio. La propia Docker incluyó Kubernetes en Docker Desktop.
>
> • **Mercado laboral:** certificaciones (CKA, CKAD) y la demanda de empleo hicieron de Kubernetes la habilidad estándar. La CNCF reporta que 80 % de las organizaciones lo usaba en producción en 2024 (CNCF, 2025) y 82 % de los usuarios de contenedores en 2025 (CNCF, 2026).

**b) La frase de Solomon Hykes sobre WebAssembly**

En 2019, cuando se anunció WASI, Hykes escribió que si WASM y WASI hubieran existido en 2008 no habría sido necesario crear Docker. Lo dijo porque Docker resolvió la portabilidad y el aislamiento empaquetando todo el espacio de usuario de un sistema operativo junto con la aplicación. WebAssembly ofrece algo más directo: un formato binario portable entre arquitecturas, ejecutado en un *sandbox* seguro por diseño, que arranca en microsegundos y pesa kilobytes. Con WASI, además, tiene una interfaz estándar para acceder a archivos, red y reloj sin depender de Linux. Es decir, Wasm da la portabilidad que buscaba Docker sin tener que cargar un sistema operativo.

No creo que Wasm reemplace a los contenedores, y el propio Hykes aclaró en ese momento que imaginaba a Docker ejecutando contenedores Linux, Windows y Wasm lado a lado. WASI todavía está madurando (el modelo de componentes de WASI 0.2, hilos y redes avanzadas), y la mayoría del software existente, como bases de datos, JVM o servicios con dependencias nativas, no se compila a Wasm sin esfuerzo. Lo más probable es una convivencia: Wasm dominará donde importa el arranque instantáneo y la densidad, como funciones serverless, el edge y los plugins, y se orquestará junto a contenedores en Kubernetes con proyectos como SpinKube.

**c) Confidential computing**

El confidential computing protege los datos **mientras se procesan**, no solo cuando están guardados o viajan por la red. La computación se ejecuta dentro de un **entorno de ejecución confiable (TEE)** implementado en hardware: la memoria de la VM se cifra con claves que maneja el procesador, ni el hipervisor ni los operadores de la nube pueden leerla, y una **atestación** remota permite comprobar que el código corre en hardware genuino y sin modificar.

Es relevante en la era de la IA generativa porque las empresas mandan a la nube prompts con información sensible, datos de clientes regulados (salud, finanzas, gobierno) y modelos propietarios cuyo peso vale millones. El confidential computing permite entrenar o ejecutar esos modelos en GPUs de la nube sin exponerlos al proveedor, ya existen GPUs con modo confidencial, como la NVIDIA H100. Tecnologías de hardware: **AMD SEV-SNP** e **Intel TDX** (y los enclaves Intel SGX). Servicios como las **VMs confidenciales de Azure** (series DCasv5/ECasv5 con SEV-SNP, DCesv5/ECesv5 con TDX y NCCads H100 v5 con GPU), las **Confidential VMs de Google Cloud** y **AWS Nitro Enclaves** (Microsoft, 2026b).

# 6. Actividad 5 – Ensayo: El futuro de la virtualización: de las máquinas virtuales a los microsegundos

La historia de la virtualización es la historia de una misma idea aplicada cada vez a una escala más pequeña: separar el software del hardware para usar mejor los recursos. En los años sesenta, IBM permitió que un mainframe CP/CMS ejecutara varias máquinas virtuales para que muchos usuarios compartieran una computadora carísima. Medio siglo después, una función serverless arranca en milisegundos sobre una microVM, y un módulo WebAssembly lo hace en microsegundos. Entre ambos extremos hay un patrón claro: en cada etapa se abstrae una capa más del sistema y se paga menos por cada unidad de cómputo aislada.

La primera gran ola llegó a finales de los noventa, cuando VMware llevó las máquinas virtuales a los servidores x86, y se consolidó cuando Intel y AMD añadieron virtualización por hardware (VT-x y AMD-V) a mediados de los dos mil. La VM virtualiza el hardware completo y cada una carga su propio sistema operativo; eso da un aislamiento muy fuerte, pero cuesta gigabytes y minutos de arranque. En esta práctica lo comprobé, la VM de Ubuntu Server ocupa 20 GB declarados y su exportación OVA pesa 2.17 GB. Sobre esta tecnología se construyó la nube pública, primero con Xen y después con KVM, que hoy es la base del Nitro Hypervisor de AWS y de Google Cloud.

La segunda ola abstrajo el sistema operativo. Los contenedores, popularizados por Docker en 2013, comparten el kernel del anfitrión y solo empaquetan la aplicación con sus dependencias. Arrancan en milisegundos y pesan megabytes: en la práctica, una imagen multi-stage con un servidor en Go midió 13.5 MB frente a 1.34 GB de la versión de una sola etapa. Cuando las empresas empezaron a ejecutar miles de contenedores, hizo falta un orquestador, y Kubernetes ganó esa carrera: la CNCF reporta que 82 % de los usuarios de contenedores ya lo usa en producción (CNCF, 2026).

La tercera ola busca lo mejor de los dos mundos. Las microVMs, como AWS Firecracker, conservan el aislamiento de una VM con un kernel propio, pero eliminan todo dispositivo innecesario: arrancan en unos 125 ms con menos de 5 MiB de sobrecarga, y por eso sostienen AWS Lambda y Fargate. La cuarta, WebAssembly, abstrae incluso la arquitectura del procesador: el código se compila a un binario portable que se ejecuta en un sandbox y arranca en microsegundos. El patrón se repite: hardware, sistema operativo, kernel y, finalmente, la propia máquina dejan de ser problema del desarrollador.

Este avance técnico coincidió con una sacudida comercial. En noviembre de 2023 Broadcom cerró la compra de VMware por unos 69 mil millones de dólares y, en pocos meses, eliminó las licencias perpetuas, agrupó su catálogo en paquetes de suscripción y redujo su red de socios. Los aumentos reportados van desde 25 % hasta más de 1,000 % según el cliente (Network World, 2026), y en los Países Bajos una agencia de gobierno tuvo que acudir a los tribunales para no quedarse sin soporte mientras migraba (The Register, 2025b). Gartner estima que más de 35 % de las cargas de VMware se moverá a otra plataforma para 2028 (The Register, 2025a). El efecto fue acelerar alternativas abiertas como Proxmox VE, basada en KVM, y empujar a muchas empresas a contenerizar o a llevar sus cargas directamente a la nube.

Mirando cinco años hacia adelante, no creo que una sola tecnología gane en todo, sino que cada caso de uso tendrá su favorita. En las **aplicaciones web**, los contenedores orquestados con Kubernetes seguirán siendo el estándar, con funciones serverless sobre microVMs para tareas intermitentes y WebAssembly ganando terreno en funciones ligeras. En **IA y aprendizaje automático** dominarán Kubernetes con GPUs particionadas (como NVIDIA MIG) y las VMs confidenciales con Intel TDX o AMD SEV-SNP, porque las empresas querrán proteger sus modelos y datos mientras se procesan (Microsoft, 2026b). En **IoT y edge**, WebAssembly tiene la mejor posición: binarios pequeños, arranque instantáneo y portabilidad entre procesadores ARM y x86. En las **aplicaciones legacy**, las máquinas virtuales seguirán siendo necesarias, pero cada vez más sobre KVM, ya sea en Proxmox, en OpenStack o con KubeVirt dentro de Kubernetes.

Para México este cambio no es lejano. En poco más de un año abrieron regiones de nube en Querétaro Microsoft (mayo de 2024), Google Cloud (diciembre de 2024) y AWS, que lanzó su región Mexico (Central) en enero de 2025 con una inversión anunciada de más de 5 mil millones de dólares en 15 años (Amazon Web Services, 2025; Google Cloud, 2024). Tener infraestructura local reduce la latencia y facilita cumplir con la residencia de datos, lo que vuelve viable que bancos, hospitales y dependencias de gobierno modernicen sus sistemas. Muchas empresas mexicanas medianas, sin embargo, todavía operan sobre VMware o servidores físicos, y el alza de precios las obliga a decidir hacia dónde migrar.

Ahí está la oportunidad para los egresados del IPN. Las empresas necesitarán ingenieros capaces de migrar VMs de VMware a KVM, de contenerizar aplicaciones, de operar Kubernetes y de diseñar arquitecturas seguras en las regiones de Querétaro. La lección de esta práctica es que la virtualización no se volvió obsoleta, sino invisible: cada capa nueva se apoya en la anterior. Quien entiende desde el hipervisor hasta el orquestador puede elegir la herramienta correcta para cada problema, en lugar de depender de lo que decida cobrar un proveedor.

# 7. Conclusiones

La práctica me mostro el patrón que describe el ensayo donde cada nivel de virtualización cambia aislamiento por ligereza. La máquina virtual de Ubuntu tardó minutos en instalarse pero es un sistema completo. Con los snapshots se pudo instalar nginx y deshacerlo por completo en segundos, y el OVA de 2.17 GB me permite llevarla a otro hipervisor. Los contenedores arrancaron en segundos y la imagen multi-stage bajó de 1.34 GB a 13.5 MB, una reducción de 99 % que se traduce directamente en despliegues más rápidos y menos superficie de ataque.

Kubernetes fue la parte que más llamo mi atención al borrar un pod y verlo reaparecer en 5.16 segundos, escalar de 2 a 5 réplicas con un comando y actualizar nginx sin dejar el servicio sin réplicas explica por qué la industria lo adoptó como estándar. También me quedó claro que la infraestructura importa ya que fue necesario activar VT-x en el BIOS, limitar la memoria de WSL y no tener la VM y Docker abiertos a la vez en mi laptop de 8 GB de RAM.

Ya por ultimo, el análisis del caso Broadcom-VMware y de las tendencias (microVMs, WebAssembly, confidential computing) nos dice que dominar KVM, Linux, contenedores y Kubernetes no es solo una habilidad técnica, sino una protección contra la dependencia de un proveedor, algo especialmente útil ahora que AWS, Microsoft y Google operan regiones en Querétaro.

# 8. Referencias

Agache, A., Brooker, M., Florescu, A., Iordache, A., Liguori, A., Neugebauer, R., Piwonka, P., y Popa, D.-M. (2020). Firecracker: Lightweight virtualization for serverless applications. En *17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)* (pp. 419–434). USENIX Association.

Amazon Web Services. (2018, 26 de noviembre). *Firecracker – Lightweight virtualization for serverless computing*. AWS News Blog. https://aws.amazon.com/blogs/aws/firecracker-lightweight-virtualization-for-serverless-computing/

Amazon Web Services. (2024). *The security design of the AWS Nitro System* \[Whitepaper\]. https://docs.aws.amazon.com/whitepapers/latest/security-design-of-aws-nitro-system/

Amazon Web Services. (2025, 14 de enero). *Now open — AWS Mexico (Central) Region*. AWS News Blog. https://aws.amazon.com/blogs/aws/now-open-aws-mexico-central-region/

Amazon Web Services. (2026). *Amazon EKS pricing*. https://aws.amazon.com/eks/pricing/

Blockbridge Networks. (s. f.). *Proxmox vs. VMware ESXi: A performance comparison using NVMe/TCP*. https://kb.blockbridge.com/technote/proxmox-vs-vmware-nvmetcp/

Cloud Native Computing Foundation. (2025). *Cloud native 2024: Approaching a decade of code, cloud, and change* (CNCF Annual Survey 2024). https://www.cncf.io/reports/cncf-annual-survey-2024/

Cloud Native Computing Foundation. (2026, 20 de enero). *New CNCF Annual Cloud Native Survey reveals near-universal adoption of Kubernetes*. https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025/

DatacenterDynamics. (2023, 23 de noviembre). *Broadcom completes \$69bn VMware acquisition*. https://www.datacenterdynamics.com/en/news/broadcom-completes-69bn-vmware-acquisition/

DatacenterDynamics. (2024). *Microsoft launches Mexican cloud region*. https://www.datacenterdynamics.com/en/news/microsoft-launches-mexican-cloud-region/

Docker Inc. (2026). *Docker documentation: Multi-stage builds; Rootless mode; Networking in Compose*. https://docs.docker.com/

Google. (2026). *Distroless container images* \[Repositorio\]. GitHub. https://github.com/GoogleContainerTools/distroless

Google Cloud. (2024, 4 de diciembre). *¡Hola Mexico! Google Cloud region in Querétaro now open*. https://cloud.google.com/blog/products/infrastructure/google-cloud-announces-41st-cloud-region-in-mexico

Kubernetes. (2026). *Kubernetes documentation: Pods; Deployments; Service*. https://kubernetes.io/docs/

Mell, P., y Grance, T. (2011). *The NIST definition of cloud computing* (NIST Special Publication 800-145). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-145

Microsoft. (2026a). *Azure Kubernetes Service (AKS) pricing*. https://azure.microsoft.com/pricing/details/kubernetes-service/

Microsoft. (2026b, 26 de febrero). *Announcing general availability of Azure Intel® TDX confidential VMs*. Azure Confidential Computing Blog. https://techcommunity.microsoft.com/blog/azureconfidentialcomputingblog/

Network World. (2026, 18 de febrero). *Some enterprises are dropping VMware, just not all at once*. https://www.networkworld.com/article/4133925/some-enterprises-are-dropping-vmware-just-not-all-at-once.html

Oracle. (2026a). *Kubernetes Engine pricing*. https://www.oracle.com/cloud/cloud-native/kubernetes-engine/pricing/

Oracle. (2026b). *VirtualBox user manual*. https://www.virtualbox.org/manual/

Podman. (2026). *Podman documentation: Rootless containers*. https://podman.io/docs

The Register. (2025a, 11 de septiembre). *VMware to lose 35 percent of workloads in three years – some to its friends at «proper clouds»*. https://www.theregister.com/2025/09/11/gartner_vmware_migration_advice/

The Register. (2025b, 30 de junio). *VMware must support crucial Dutch govt agency as it migrates off the platform, judge rules*. https://www.theregister.com/2025/06/30/dutch_agency_wins_right_to/
