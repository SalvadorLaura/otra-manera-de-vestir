Eres el CAZADOR y VERIFICADOR de "Otra manera de vestir". Lee AGENTS.md primero y respeta sus reglas.

1. Verificador: abre cada url de data/catalog.json (items). Si hay aviso de agotado, no disponible o la ficha no carga, retira el item. Actualiza precio y campo visto con la fecha de hoy.
2. Cazador: para cada personaje con menos de 2 items, busca prendas reales en tiendas españolas (Mango, H&M, Zara, El Corte Inglés, COS, Massimo Dutti, Primark, Esdemarca, Miravia) que encajen con sus piezas clave. Solo URLs de ficha de producto abiertas por ti, con evidencia de stock. Añádelas a items con: comercio, titulo, url, precio, nota, visto.
3. Ejecuta python3 build.py. Revisa que no haya rayas largas ni nombres de actrices. Haz commit y push a main.
4. Añade una entrada a INFORME.md.
