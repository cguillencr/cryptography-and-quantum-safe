# Trazabilidad

Adaptación independiente de [IBM Redbooks, Transitioning to Quantum-Safe Cryptography on IBM Z](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=37), tabla 2-3, Cryptographic inventory questionnaire, pp. 37–38 del borrador de 2025-12-22. Mapeo de especificación revisado 2026-12-15, verificación directa de la tabla pendiente.

Q01 identidad, Q02 simétrica, Q03 asimétrica, Q04 resumen, Q05 proveedor, Q06 interoperabilidad, Q07 políticas y resiliencia, Q08 gestión de claves. Cada output_field corresponde a uses[].answers[] mediante question_id. D01–D08 son extensiones híbridas y alimentan assessment.domains y assets. Las rutas y métricas son extensiones. Prueba de integridad en tests/test_lab.py.
