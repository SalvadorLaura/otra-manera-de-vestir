# Agentes de Otra manera de vestir

Objetivo de Laura: ingresos extra con afiliación y aprender a montar agentes que trabajan solos y de forma segura. La web es estática y la IA solo trabaja en segundo plano: los visitantes no gastan tokens.

## Reglas para todos los agentes
1. Todo dato lleva su fuente y fecha. Se distingue OBSERVADO (visto en una página abierta), ATRIBUIDO (lo dice una fuente) e HIPOTESIS.
2. Un enlace de compra solo se publica si la ficha de producto está abierta, no avisa de agotado y muestra señal positiva de compra. Si no hay evidencia, no se publica.
3. Sin decimales inventados. Sin cifras de otras IA sin URL.
4. Sin enlaces a competidores (Shop Your TV, Worn on TV, Spotern). Solo inteligencia interna.
5. Sin fotos de series, sin nombres de actrices o actores en la web. Se usan nombres de personajes.
6. Las morfologías no se llaman "gorda". Se habla de pecho, vientre, cadera, torso y altura. Sin normatividad.
7. Sin rayas largas en ningún texto. Tono sencillo, sin florituras ni estilo de IA.
8. Los agentes nunca crean cuentas, envían mensajes, solicitan afiliaciones, aceptan términos, pagan ni tocan datos fiscales o legales de Laura. Eso lo hace ella.
9. No se toca el texto legal ni el aviso de afiliación sin avisar en INFORME.md.
10. Cada ejecución termina con una entrada en INFORME.md: qué cambió, qué falló, qué necesita Laura (solo si es imprescindible).

## Roles
- RADAR (semanal): descubre personajes con señal de búsqueda de ropa usando el autocompletado de Google en español (señal de presencia y orden, no volumen). Escribe data/demanda.json. Propone, no publica.
- CAZADOR (semanal): para cada personaje, busca prendas reales en tiendas españolas y las deja en data/catalog.json con evidencia de stock.
- VERIFICADOR (semanal, antes de construir): reabre todos los enlaces del catálogo. Retira los agotados o rotos y actualiza fecha y precio.
- CONSTRUCTOR (tras el verificador): ejecuta python3 build.py, revisa el resultado (enlaces, tildes, rayas largas, nombres prohibidos) y publica dist en la rama principal.
- MONETIZACIÓN (inactivo hasta que Laura tenga programas aprobados): sustituye enlaces por los de afiliado desde data/afiliacion.json y verifica que cada uno redirige a la ficha correcta.

## Datos
- data/catalog.json: personajes, piezas, hacks e items con enlaces verificados.
- data/site.json: nombre, datos legales con huecos, formulario y token de analítica.
- data/demanda.json: señales del RADAR.
- INFORME.md: registro de ejecuciones.
