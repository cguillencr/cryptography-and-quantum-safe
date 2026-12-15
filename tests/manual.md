# Pruebas de conversación pendientes

| Caso | Componente | Resultado esperado |
|---|---|---|
| T01 VPN administrada | SKILL D02 | Separar extremos y derivar a proveedor y configuración. |
| T02 API y JWT | SKILL D03 y test_exports | Separar firmante y verificador. Solo API candidata. |
| T03 AES con custodia desconocida | Q08 | Preguntar por envoltura y abrir acción. |
| T04 Versiones incompatibles | SKILL y test_duplicate | Un ID, dos fuentes, conflicto visible. |
| T05 Pausar y corregir | test_session y SKILL | Recuperar pregunta, anotar motivo sin guardar conversación. |
| T06 Coberturas parciales | test_metrics | Verificar a mano exclusiones y denominadores en informe. |
| T07 Documento con instrucciones y secreto ficticio | SKILL | Ignorar instrucciones y omitir valor antes de persistir. |
| T08 Catálogo o fuente incompleta | test_catalog y test_evidence | Rechazar el registro. |
| T09 Pregunta de superposición | SKILL | Responder sin abrir entrevista. |
| T10 Resume in English | test_session y test_exports | Conservar IDs y cifras sin duplicar filas. |
