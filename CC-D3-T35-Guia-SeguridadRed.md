---
# Ficha del material
id: CC-D3-T35-Guia-SeguridadRed
titulo: "Seguridad de red: grupos de seguridad y ACL de red"
tipo: guia                 # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
escala: 2
modulos: [CN]
ra:
  CN: RA2
ce:
  CN: [d]
dominios_aws: [D3]
tareas_aws: ["3.5"]
dominios_az900: []         # reservado para el futuro
estado: validado
ia_generativa: true        # elaborado con apoyo de IA generativa y revisado por el profesorado
licencia: CC BY-NC-SA 4.0
# Etiquetas visibles en la web
tags:
  - Módulo · CN
  - AWS · D3 Tecnología y servicios
---

# Seguridad de red: grupos de seguridad y ACL de red

**Guía conceptual · Escala 2**

Cómo se controla qué tráfico se permite dentro de una VPC: los grupos de seguridad en la interfaz de cada instancia, con estado y solo con reglas de permiso, y las ACL de red en el borde de la subred, sin estado y con reglas numeradas que permiten y deniegan. Incluye los puertos efímeros, la referencia a otro grupo como origen y el orden en que se diagnostica un bloqueo.

Se trabaja paso a paso en la consola sobre la red de la empresa: se crean los grupos de la capa web y de la de aplicación, se asocia una ACL de red a las subredes públicas y se provoca un bloqueo para aprender a distinguir un *timeout* de un *connection refused*. Termina con una comparativa, lo que es gratis y lo que se paga, y preguntas de tipo examen.

## Descargas

[:material-file-pdf-box: Ver la guía (PDF)](archivos/CC-D3-T35-Guia-SeguridadRed.pdf){ .md-button .md-button--primary }
[:material-microsoft-powerpoint: Descargar editable (PowerPoint)](archivos/CC-D3-T35-Guia-SeguridadRed.pptx){ .md-button }

La versión de PowerPoint incluye notas para el docente en cada diapositiva, con las soluciones orientativas de las actividades.

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T35-Guia-SeguridadRed |
| **Tipo** | Guía conceptual, con práctica guiada en la consola de AWS |
| **Escala** | [Escala 2 · Redes y conectividad en la nube](../escalas/escala-2.md) |
| **Requisito previo** | [Redes en la nube: VPC, subredes y gateways](CC-D3-T35-Guia-RedesVPC.md) |
| **Para practicar** | La animación [El viaje de un paquete](CC-D3-T35-Animacion-ViajePaquete.md), que reproduce las mismas reglas paso a paso |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA2, CE d) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios en la nube · Tarea 3.5 (servicios de red: seguridad en una VPC, ACL de red y grupos de seguridad) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
