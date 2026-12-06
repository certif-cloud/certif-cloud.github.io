---
# Ficha del material
id: CC-D3-T35-Guia-ConexionRedes
titulo: "Conexión entre redes: emparejamiento, VPN y conexiones directas"
tipo: guia                 # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
escala: 2
modulos: [CN]
ra:
  CN: RA2
ce:
  CN: [e]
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

# Conexión entre redes: emparejamiento, VPN y conexiones directas

**Guía conceptual · Escala 2**

Cómo se conecta una VPC con otras redes. Dentro de AWS: el emparejamiento de VPC y sus límites, AWS Transit Gateway, el uso compartido de VPC y los puntos de enlace (AWS PrivateLink). Hacia fuera: la VPN de sitio a sitio, AWS Client VPN y AWS Direct Connect. Incluye también el papel de Amazon Route 53 cuando se unen dos redes.

Cada opción se presenta con una analogía, lo que cuesta y cuándo elegirla. Termina con tablas de decisión, palabras clave de examen, las equivalencias en Azure y casos tipo examen.

## Descargas

[:material-file-pdf-box: Ver la guía (PDF)](archivos/CC-D3-T35-Guia-ConexionRedes.pdf){ .md-button .md-button--primary }
[:material-microsoft-powerpoint: Descargar editable (PowerPoint)](archivos/CC-D3-T35-Guia-ConexionRedes.pptx){ .md-button }

La versión de PowerPoint incluye notas para el docente en cada diapositiva, con las soluciones orientativas de las actividades.

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T35-Guia-ConexionRedes |
| **Tipo** | Guía conceptual |
| **Escala** | [Escala 2 · Redes y conectividad en la nube](../escalas/escala-2.md) |
| **Requisito previo** | [Redes en la nube: VPC, subredes y gateways](CC-D3-T35-Guia-RedesVPC.md) |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA2, CE e) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios en la nube · Tarea 3.5 (servicios de red: opciones de conectividad y propósito de Route 53) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
