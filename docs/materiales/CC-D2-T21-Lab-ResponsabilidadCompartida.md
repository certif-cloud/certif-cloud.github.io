---
# Ficha del material
id: CC-D2-T21-Lab-ResponsabilidadCompartida
titulo: "¿Quién se encarga de qué? Responsabilidad compartida"
tipo: laboratorio          # guia | laboratorio | video | banco-preguntas | plantilla-iac | animacion
escala: 1
modulos: [CN]
ra:
  CN: RA1
ce:
  CN: [a, b, c, d]
dominios_aws: [D2, D3]
tareas_aws: ["2.1", "3.1"]
dominios_az900: []         # reservado para el futuro
estado: validado
ia_generativa: true        # elaborado con apoyo de IA generativa y revisado por el profesorado
licencia: CC BY-NC-SA 4.0
# Etiquetas visibles en la web
tags:
  - Módulo · CN
  - AWS · D2 Seguridad y cumplimiento
  - AWS · D3 Tecnología y servicios
---

# ¿Quién se encarga de qué? Responsabilidad compartida

**Laboratorio guiado · Escala 1**

Laboratorio individual de dos horas en la consola de AWS. El alumnado despliega una instancia EC2 con Terraform (IaaS), crea un bucket S3 desde la consola (servicio gestionado) y analiza dos aplicaciones SaaS que ya usa, para comprobar qué tareas le tocan a él y cuáles asume el proveedor en cada caso. Con lo observado completa una tabla comparativa, elige modelo de servicio en cuatro situaciones y resuelve un caso de nube pública, privada o híbrida para una clínica veterinaria.

Incluye la rúbrica de calificación de los cuatro criterios del RA1, los recuadros para respuestas y capturas, ejercicios opcionales (un reto con IA y preguntas tipo examen CLF-C02) y una tabla de equivalencias entre AWS y Azure.

## Descargas

[:material-file-pdf-box: Ver el laboratorio (PDF)](archivos/CC-D2-T21-Lab-ResponsabilidadCompartida.pdf){ .md-button .md-button--primary }
[:material-microsoft-word: Descargar para completar (Word)](archivos/CC-D2-T21-Lab-ResponsabilidadCompartida.docx){ .md-button }

El alumnado completa la versión de Word con sus respuestas y capturas y la entrega.

!!! warning "Usa recursos reales de AWS"
    Al terminar hay que destruir la instancia con `terraform destroy` y borrar el bucket: un recurso olvidado sigue generando gasto.

## Ficha

| | |
|---|---|
| **Código** | CC-D2-T21-Lab-ResponsabilidadCompartida |
| **Tipo** | Laboratorio guiado (individual, 2 horas) |
| **Escala** | [Escala 1 · Fundamentos de la computación en la nube](../escalas/escala-1.md) |
| **Requisito previo** | [Kit de Supervivencia](../kit/index.md): credenciales de AWS e instancia EC2 desplegada con Terraform |
| **Módulo y RA** | Computación en la Nube (CIFC01) · RA1, CE a), b), c) y d) |
| **AWS Cloud Practitioner (CLF-C02)** | Dominio 2 · Tarea 2.1 (modelo de responsabilidad compartida) · Dominio 3 · Tarea 3.1 (modelos de implementación) |
| **Plataforma** | AWS, con equivalencias en Azure |
| **Elaboración** | Con apoyo de IA generativa y revisado por el profesorado |
| **Licencia** | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) |

!!! note "Logotipos"
    Los logotipos que aparecen en el material pertenecen a sus respectivos titulares y no están incluidos en la licencia CC BY-NC-SA.
