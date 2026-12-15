# Quantum Safe Lab

Guía independiente en español para preparar una primera evaluación de criptografía poscuántica (PQC). El caso ficticio sigue una API que valida firmas, un emisor externo y una VPN. Se puede practicar sin hardware cuántico.

| Recorrido | Resultado |
|---|---|
| [Mapa de IBM Quantum](docs/productos.md) | Distinguir productos, canales de distribución y responsabilidades |
| [Formación en ocho semanas](docs/plan.md) | Preparar una propuesta de migración defendible |
| [Diagnóstico de activos y bibliotecas](docs/diagnostico.md) | Relacionar inventario, evidencia y responsables |
| [Skill de Bob](.bob/skills/quantum-safe-discovery/README.md) | Entrevistar y exportar un alcance |
| [Explorer en macOS](docs/explorer.md) | Plan para obtener un primer inventario local |

## Práctica de cinco minutos

Desde la raíz, con Python 3.10 o posterior y sin paquetes adicionales, ejecutá una vez la inicialización. Usá otro ID si ya existe demo.

~~~sh
S=.bob/skills/quantum-safe-discovery/scripts/assessment.py
python3 "$S" init demo --demo
python3 "$S" resume demo
python3 "$S" validate demo
python3 "$S" export demo
cat assessments/demo/summary.md
python3 -m unittest discover -s tests -v
~~~

Compará el informe con [el resultado de referencia](fixtures/expected/summary.md). Revisá por qué solo la API aparece en qse-scope.csv. El inventario de entrevista y el CBOM generado por Explorer son entregables distintos. Guardá cualquier evidencia real en un espacio autorizado fuera de Git. Este repositorio contiene únicamente ejemplos sintéticos y enlaces públicos.
