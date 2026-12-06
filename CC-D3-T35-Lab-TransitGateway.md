---
# Ficha del material
id: CC-D3-T35-Lab-TransitGateway
titulo: "Une tres redes con un Transit Gateway"
tipo: laboratorio          # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
escala: 2
modulos: [CN]
ra:
  CN: RA2
ce:
  CN: [e]
dominios_aws: [D3, D4]
tareas_aws: ["3.5", "4.2"]
dominios_az900: []         # reservado para el futuro
estado: validado
ia_generativa: true        # elaborado con apoyo de IA generativa y revisado por el profesorado
licencia: CC BY-NC-SA 4.0
# Etiquetas visibles en la web
tags:
  - Módulo · CN
  - AWS · D3 Tecnología y servicios
  - AWS · D4 Facturación, precios y soporte
---

# Une tres redes con un Transit Gateway

**Laboratorio guiado · Escala 2**

Laboratorio individual de dos horas en la consola de AWS, paso a paso. A la red de la empresa del primer laboratorio se suman dos VPC nuevas, desarrollo y datos, y las tres se conectan a través de un único AWS Transit Gateway: se crean el concentrador y sus tres adjuntos, se lee su tabla de rutas con las rutas propagadas y se añaden en cada VPC las rutas que llevan el tráfico hacia él.

Antes de empezar se estima el coste con la AWS Pricing Calculator y se compara con el del emparejamiento. Cinco pruebas demuestran que el Transit Gateway es transitivo (desarrollo llega a datos sin ninguna conexión directa entre ellas) y que no da salida a Internet. Termina con la limpieza en orden, la lista de cotejo, ejercicios sobre segmentación con varias tablas de rutas y una tabla de problemas frecuentes.

## Descargas

[:material-file-pdf-box: Ver el laboratorio (PDF)](archivos/CC-D3-T35-Lab-TransitGateway.pdf){ .md-button .md-button--primary }
[:material-microsoft-word: Descargar para completar (Word)](archivos/CC-D3-T35-Lab-TransitGateway.docx){ .md-button }

El alumnado completa la ficha de su red y la tabla de pruebas y entrega el documento en PDF.

!!! warning "Usa recursos reales de AWS"
    El Transit Gateway cobra unos 0,05 $/h por cada adjunto aunque no pase tráfico. Al terminar hay que borrar, en este orden, las instancias, los adjuntos, el Transit Gateway y las dos VPC nuevas: olvidado un mes, este montaje cuesta más de 130 $.

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T35-Lab-TransitGateway |
| **Tipo** | Laboratorio guiado (individual, 2 horas) |
| **Escala** | [Escala 2 · Redes y conectividad en la nube](../escalas/escala-2.md) |
| **Requisito previo** | La red del laboratorio [Construye la red de la empresa en AWS](CC-D3-T35-Lab-RedEmpresaConsola.md), y la guía [Conexión entre redes](CC-D3-T35-Guia-ConexionRedes.md) |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA2, CE e) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios · Tarea 3.5 (servicios de red: AWS Transit Gateway) · Dominio 4 · Facturación, precios y soporte · Tarea 4.2 (Calculadora de precios de AWS) |
| **Plataforma** | AWS (AWS Academy Learner Lab) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
