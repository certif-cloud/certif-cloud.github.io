---
# Ficha del material
id: CC-D3-T35-Lab-RedEmpresaConsola
titulo: "Construye la red de la empresa en AWS"
tipo: laboratorio          # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
escala: 2
modulos: [CN]
ra:
  CN: RA2
ce:
  CN: [a, b, c, d]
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

# Construye la red de la empresa en AWS

**Laboratorio guiado · Escala 2**

Laboratorio individual de dos horas en la consola de AWS. El alumnado monta desde cero la red de una pequeña empresa: una VPC con direccionamiento IPv4 e IPv6, subredes públicas y privadas en dos zonas, los tres tipos de gateway, dos instancias y su filtrado con grupos de seguridad y una ACL de red. No es una guía paso a paso, sino una lista de requisitos: cada cual decide cómo cumplirlos.

Antes de tocar la consola se dibuja la red y se estima su coste con la AWS Pricing Calculator. Al final, la red se da por buena con cinco pruebas objetivas. Incluye la lista de cotejo, preguntas para la entrega, ejercicios para profundizar sobre el papel, pistas y una tabla de problemas frecuentes.

## Descargas

[:material-file-pdf-box: Ver el laboratorio (PDF)](archivos/CC-D3-T35-Lab-RedEmpresaConsola.pdf){ .md-button .md-button--primary }
[:material-microsoft-word: Descargar editable (Word)](archivos/CC-D3-T35-Lab-RedEmpresaConsola.docx){ .md-button }

La entrega es un único documento, en PDF o Markdown, con el diagrama, la estimación, las salidas de las pruebas y las capturas que se piden.

!!! warning "Usa recursos reales de AWS"
    Las instancias, las IPv4 públicas y el recurso que da salida a las subredes privadas cobran por hora aunque no se usen. Antes de cerrar hay que terminar las instancias, borrar ese recurso y liberar las IP elásticas.

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T35-Lab-RedEmpresaConsola |
| **Tipo** | Laboratorio guiado (individual, 2 horas) |
| **Escala** | [Escala 2 · Redes y conectividad en la nube](../escalas/escala-2.md) |
| **Requisito previo** | [Redes en la nube: VPC, subredes y gateways](CC-D3-T35-Guia-RedesVPC.md), con su anexo de IPv6, y [El viaje de un paquete](CC-D3-T35-Animacion-ViajePaquete.md) |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA2, CE a), b), c) y d) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios · Tarea 3.5 (servicios de red y seguridad en una VPC) · Dominio 4 · Facturación, precios y soporte · Tarea 4.2 (Calculadora de precios de AWS) |
| **Plataforma** | AWS (AWS Academy Learner Lab) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
