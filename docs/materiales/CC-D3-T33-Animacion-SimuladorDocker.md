---
# Ficha del material
id: CC-D3-T33-Animacion-SimuladorDocker
titulo: "Docker: lo que pasa dentro de la VM"
tipo: animacion            # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
escala: kit                # material propio del Kit de Supervivencia
kit: docker
modulos: []                # los materiales propios del Kit no llevan módulo
ra: {}
ce: {}
dominios_aws: [D3]
tareas_aws: ["3.3"]
dominios_az900: []         # reservado para el futuro
estado: validado
ia_generativa: true        # elaborado con apoyo de IA generativa y revisado por el profesorado
licencia: CC BY-NC-SA 4.0
# Etiquetas visibles en la web
tags:
  - AWS · D3 Tecnología y servicios
---

# Docker: lo que pasa dentro de la VM

**Animación interactiva · Kit de Supervivencia · Docker**

Un simulador de terminal para ver qué hacen por dentro los comandos de Docker: escribes un comando (o pulsas uno de los botones) y la animación muestra qué cambia dentro de la máquina virtual. Tiene seis laboratorios cortos, y cada uno desbloquea una idea clave cuando se completa.

<iframe class="animacion-marco" src="../archivos/CC-D3-T33-Animacion-SimuladorDocker.html" title="Animación interactiva: Docker, lo que pasa dentro de la VM" loading="lazy"></iframe>

[:material-fullscreen: Ver a pantalla completa](archivos/CC-D3-T33-Animacion-SimuladorDocker.html){ .md-button .md-button--primary target="_blank" rel="noopener" }
[:material-download: Descargar (funciona sin conexión)](archivos/CC-D3-T33-Animacion-SimuladorDocker.html){ .md-button download="CC-D3-T33-Animacion-SimuladorDocker.html" }

La animación es un único archivo HTML: no necesita conexión ni instalar nada, y funciona en el móvil.

## Qué se ve en la animación

Descripción en texto de los seis laboratorios, como alternativa accesible a la animación:

1. **Imagen y contenedor.** Al lanzar el primer contenedor, la imagen de Nginx baja del registro (Docker Hub) a la VM. Al lanzar un segundo contenedor no se vuelve a descargar: una imagen sirve para muchos contenedores. Borrar un contenedor no borra la imagen, y no se puede borrar una imagen mientras la use un contenedor.
2. **Puertos.** Con `-p 8080:80`, Docker reenvía el puerto 8080 de la VM al 80 del contenedor. Cada puerto de la VM tiene un solo dueño: si ya está ocupado, el contenedor se crea pero no arranca.
3. **Contenedores efímeros.** Lo que se cambia dentro de un contenedor se guarda en su capa de escritura. Sobrevive a `stop` y `start`, pero se pierde al borrar el contenedor y crearlo de nuevo.
4. **Bind mounts.** Una carpeta de la VM aparece dentro del contenedor: al editar el archivo en la VM, el contenedor lo sirve al momento. Con `:ro` el contenedor no puede escribir en ella. Si se escribe `-v html:` sin ruta, Docker crea un volumen con nombre en lugar de montar la carpeta.
5. **`nginx -t` y proceso principal.** Los cambios de configuración se aplican editando, comprobando con `nginx -t` y recargando. Una recarga con errores se rechaza y el sitio sigue funcionando; un reinicio con errores deja el contenedor parado en `Exited (1)`, y `docker logs` indica el archivo y la línea del fallo.
6. **Docker Compose.** El archivo `docker-compose.yml` describe el despliegue; `docker compose up -d` recrea solo lo que cambia. Con `restart: unless-stopped` el contenedor vuelve solo tras reiniciar la VM, salvo que se haya parado a mano. `docker compose down` borra el contenedor y la red, pero no las carpetas de la VM.

## Y en AWS…

Lo que se practica aquí (imágenes, contenedores, puertos, volúmenes y archivos que describen un despliegue) es la base para entender los servicios de contenedores de AWS que entran en el examen Cloud Practitioner (tarea 3.3):

- **Amazon ECS:** el servicio de AWS para ejecutar y gestionar contenedores.
- **Amazon EKS:** Kubernetes gestionado por AWS.
- **AWS Fargate:** ejecuta los contenedores de ECS o EKS sin tener que gestionar servidores.

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T33-Animacion-SimuladorDocker |
| **Tipo** | Animación interactiva |
| **Dónde** | [Kit de Supervivencia · Docker](../kit/docker.md) |
| **Módulo** | Conocimiento previo para todos los módulos (material propio del Kit) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios en la nube · Tarea 3.3 (contenedores) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
