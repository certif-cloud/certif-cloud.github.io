---
# Ficha del material
id: CC-D3-T35-Lab-InterconexionVPC
titulo: "Conecta tu red con la de un compañero"
tipo: laboratorio          # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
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

# Conecta tu red con la de un compañero

**Laboratorio guiado · Escala 2**

Laboratorio en parejas de una hora en la consola de AWS. Cada persona trabaja en su propia cuenta y conecta la VPC del laboratorio anterior con la de su pareja mediante un emparejamiento entre cuentas: acuerdan los datos, uno solicita la conexión y el otro la acepta, y cada uno añade en su lado la ruta y el permiso que hacen falta.

Cinco pruebas demuestran qué permite el camino y qué no: los dos servidores se hablan por direcciones privadas, la salida a Internet no cambia y el resto de redes sigue siendo inalcanzable. Incluye la ficha del acuerdo, la tabla de pruebas, la lista de cotejo, ejercicios para preparar la defensa y una tabla de problemas frecuentes.

## Descargas

[:material-file-pdf-box: Ver el laboratorio (PDF)](archivos/CC-D3-T35-Lab-InterconexionVPC.pdf){ .md-button .md-button--primary }
[:material-microsoft-word: Descargar para completar (Word)](archivos/CC-D3-T35-Lab-InterconexionVPC.docx){ .md-button }

El alumnado completa la ficha del acuerdo y la tabla de pruebas y entrega el documento en PDF.

!!! warning "Usa recursos reales de AWS"
    La instancia cobra por hora mientras exista: hay que terminarla al acabar. La VPC y la conexión de emparejamiento no tienen coste por hora y se borran cuando llegue la corrección.

## Ficha

| | |
|---|---|
| **Código** | CC-D3-T35-Lab-InterconexionVPC |
| **Tipo** | Laboratorio guiado (en parejas, 1 hora) |
| **Escala** | [Escala 2 · Redes y conectividad en la nube](../escalas/escala-2.md) |
| **Requisito previo** | La red del laboratorio [Construye la red de la empresa en AWS](CC-D3-T35-Lab-RedEmpresaConsola.md), y la guía [Conexión entre redes](CC-D3-T35-Guia-ConexionRedes.md) |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA2, CE e) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 3 · Tecnología y servicios · Tarea 3.5 (servicios de red: componentes y seguridad de una VPC) |
| **Plataforma** | AWS (AWS Academy Learner Lab) |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
