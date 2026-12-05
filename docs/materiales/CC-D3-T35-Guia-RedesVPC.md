---
# Ficha del material
id: CC-D3-T35-Guia-RedesVPC
titulo: "Redes en la nube: VPC, subredes y gateways"
tipo: guia                 # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
escala: 2
modulos: [CN]
ra:
  CN: RA2
ce:
  CN: [a, b, c]
dominios_aws: [D3]
tareas_aws: ["3.5", "3.2"]
dominios_az900: []         # reservado para el futuro
estado: validado
ia_generativa: true        # elaborado con apoyo de IA generativa y revisado por el profesorado
licencia: CC BY-NC-SA 4.0
# Etiquetas visibles en la web
tags:
  - Módulo · CN
  - AWS · D3 Tecnología y servicios
---

# Redes en la nube: VPC, subredes y gateways

**Guía conceptual · Escala 2**

Cómo se construye en AWS la red de una empresa, pieza a pieza: la VPC y su bloque CIDR, las subredes públicas y privadas en dos zonas de disponibilidad, las tablas de rutas, el direccionamiento IPv4 e IPv6, la interfaz de red elástica, la IP elástica y las tres puertas de salida (Internet Gateway, NAT Gateway y gateway de solo salida IPv6).

Cada concepto va seguido de su paso en la consola de AWS y de lo que cuesta. Termina con las pruebas de funcionamiento, el cálculo del coste del laboratorio, el borrado de los recursos en orden y preguntas de tipo examen.

## Descargas

[:material-file-pdf-box: Ver la guía (PDF)](archivos/CC-D3-T35-Guia-RedesVPC.pdf){ .md-button .md-button--primary }
[:material-microsoft-powerpoint: Descargar editable (PowerPoint)](archivos/CC-D3-T35-Guia-RedesVPC.pptx){ .md-button }

La versión de PowerPoint incluye notas para el docente en cada diapositiva, con las soluciones orientativas de las actividades.

## Anexo: IPv6 en AWS y gateway de solo salida

Amplía la parte de IPv6 de la guía: cómo se escribe y se abrevia una dirección IPv6, qué tipos hay, cómo se añade IPv6 a una VPC que ya existe, el gateway de Internet de solo salida, las rutas `::/0` y las reglas de seguridad para IPv6.

[:material-file-pdf-box: Ver el anexo (PDF)](archivos/CC-D3-T35-Guia-RedesVPC-AnexoIPv6.pdf){ .md-button .md-button--primary }
[:material-microsoft-powerpoint: Descargar editable (PowerPoint)](archivos/CC-D3-T35-Guia-RedesVPC-AnexoIPv6.pptx){ .md-button }

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T35-Guia-RedesVPC |
| **Tipo** | Guía conceptual, con práctica guiada en la consola de AWS |
| **Escala** | [Escala 2 · Redes y conectividad en la nube](../escalas/escala-2.md) |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA2, CE a), b) y c) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios en la nube · Tareas 3.5 (servicios de red: componentes de una VPC) y 3.2 (infraestructura global: zonas de disponibilidad y alta disponibilidad) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
