---
# Ficha del material
id: CC-D3-T35-Animacion-ViajePaquete
titulo: "El viaje de un paquete: grupos de seguridad y ACL de red"
tipo: animacion
escala: 2
modulos: [CN]
ra:
  CN: RA2
ce:
  CN: [d]
dominios_aws: [D3]
tareas_aws: ["3.5"]
dominios_az900: []
estado: validado
ia_generativa: true
licencia: CC BY-NC-SA 4.0
# Etiquetas visibles en la web
tags:
  - Módulo · CN
  - AWS · D3 Tecnología y servicios
---

# El viaje de un paquete: grupos de seguridad y ACL de red

**Animación interactiva · Escala 2**

Un simulador para seguir un paquete por los tres puntos que atraviesa al llegar a una instancia de una VPC: la tabla de rutas, la ACL de red de la subred y el grupo de seguridad de la instancia. Se encienden y se apagan reglas, se lanza el paquete y se ve dónde se queda, a la ida y a la vuelta.

<iframe class="animacion-marco" src="../archivos/CC-D3-T35-Animacion-ViajePaquete.html" title="Animación interactiva: el viaje de un paquete, grupos de seguridad y ACL de red" loading="lazy"></iframe>

[:material-fullscreen: Ver a pantalla completa](archivos/CC-D3-T35-Animacion-ViajePaquete.html){ .md-button .md-button--primary target="_blank" rel="noopener" }
[:material-download: Descargar (funciona sin conexión)](archivos/CC-D3-T35-Animacion-ViajePaquete.html){ .md-button download="CC-D3-T35-Animacion-ViajePaquete.html" }

La animación es un único archivo HTML: no necesita conexión ni instalar nada, y funciona en el móvil.

## Qué se ve en la animación

Descripción en texto de las tres partes, como alternativa accesible a la animación:

1. **Simulador.** Hay seis pruebas sobre una instancia web de una subred pública:
    - Una visita a la web por el puerto 80 completa la ida y la vuelta.
    - Un intento de SSH desde Internet lo corta la ACL de red. El mismo SSH desde el aula pasa.
    - Una IP atacante llega a la web hasta que se activa una regla Deny en la ACL: el grupo de seguridad solo sabe permitir, no denegar.
    - En el puerto 8080 el grupo de seguridad descarta el paquete en silencio (*timeout*). Si se abre ese puerto, el paquete llega a la instancia, pero como no hay ningún servicio escuchando, el sistema lo rechaza al momento (*connection refused*).
    - En `apt update` es la instancia la que llama fuera. Si se quita la ruta al Internet Gateway, o las reglas de los puertos efímeros de la ACL, se ve qué parte del recorrido se rompe.
2. **Con estado / sin estado.** La misma conexión HTTPS, paso a paso. El grupo de seguridad apunta la conexión y deja salir la respuesta sin mirar sus reglas de salida. La ACL de red no recuerda nada: la respuesta, que va a un puerto efímero del cliente, necesita su propia regla de salida (TCP 1024-65535).
3. **Retos.** Cuatro diagnósticos típicos:
    - `apt update` se queda colgado: faltan reglas de la ACL para la ida y la vuelta.
    - Una IP ataca a toda una subred: se bloquea con una regla Deny en la ACL.
    - Un *connection refused* inmediato: la red deja pasar el paquete, pero no hay servicio escuchando.
    - El origen de una regla para instancias que se crean y se destruyen: el propio grupo de seguridad.

## Y en AWS…

En el examen AWS Certified Cloud Practitioner, los grupos de seguridad y las ACL de red son los componentes de seguridad de una VPC. Conviene recordar las diferencias:

| | Grupo de seguridad | ACL de red |
|---|---|---|
| Se aplica a | La interfaz de red de cada instancia | Toda la subred |
| Estado | Con estado: la respuesta sale sola | Sin estado: ida y vuelta, cada una con su regla |
| Reglas | Solo de permiso | De permiso y de denegación, por orden de número |

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T35-Animacion-ViajePaquete |
| **Tipo** | Animación interactiva |
| **Escala** | [Escala 2 · Redes y conectividad en la nube](../escalas/escala-2.md) |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA2, CE d) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios en la nube · Tarea 3.5 (servicios de red: seguridad en una VPC) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
