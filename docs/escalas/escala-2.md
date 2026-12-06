# Escala 2 · Redes y conectividad en la nube

**Resultado de aprendizaje (CIFC01):** RA2. Configura y gestiona redes y conectividad en la nube.

## Qué se trabaja

Redes virtuales, subredes públicas y privadas, tablas de rutas, direccionamiento IPv4 e IPv6, IP públicas y elásticas, puertas de enlace, grupos de seguridad, listas de control de acceso de red, acceso remoto seguro y conexión entre redes.

## Recursos

### Guías
- [Redes en la nube: VPC, subredes y gateways](../materiales/CC-D3-T35-Guia-RedesVPC.md): una red con subredes públicas y privadas construida pieza a pieza en la consola de AWS, con lo que cuesta cada recurso. Incluye un anexo sobre IPv6 y el gateway de solo salida.
- [Seguridad de red: grupos de seguridad y ACL de red](../materiales/CC-D3-T35-Guia-SeguridadRed.md): quién puede hablar con quién dentro de la VPC, las dos capas de filtrado y cómo saber cuál está bloqueando el tráfico.
- [Conexión entre redes: emparejamiento, VPN y conexiones directas](../materiales/CC-D3-T35-Guia-ConexionRedes.md): cómo se une una VPC con otras VPC, con un servicio concreto o con la red de la empresa, cuánto cuesta cada opción y cuál elegir en cada caso.

### Laboratorios guiados
- [Construye la red de la empresa en AWS](../materiales/CC-D3-T35-Lab-RedEmpresaConsola.md): una VPC completa montada en la consola a partir de requisitos, no de instrucciones, con presupuesto previo y cinco pruebas para demostrar que funciona.
- [Conecta tu red con la de un compañero](../materiales/CC-D3-T35-Lab-InterconexionVPC.md): en parejas, cada uno desde su cuenta, se emparejan las dos VPC y se comprueba con cinco pruebas qué permite el camino y qué no.
- [Une tres redes con un Transit Gateway](../materiales/CC-D3-T35-Lab-TransitGateway.md): paso a paso, tres VPC conectadas a un único Transit Gateway; las pruebas demuestran la transitividad que el emparejamiento no tiene.

### Videotutoriales
*Próximamente.*

### Preguntas de práctica
*Próximamente.*

### Plantillas de Infraestructura como Código
*Próximamente.*

### Animaciones interactivas
- [El viaje de un paquete: grupos de seguridad y ACL de red](../materiales/CC-D3-T35-Animacion-ViajePaquete.md): enciende y apaga reglas y sigue un paquete por la tabla de rutas, la ACL de red y el grupo de seguridad, a la ida y a la vuelta.
