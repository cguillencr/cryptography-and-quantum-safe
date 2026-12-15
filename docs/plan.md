# De fundamentos a consultoría PQC

Ruta sugerida de 8 semanas, 4 horas por semana. Reservá una hora para lectura, dos para práctica y una para explicar el resultado a otra persona. Si ya comenzaste Single systems, continuá desde estados probabilísticos y medición.

| Semana | Estudio y ejercicio | Criterio para avanzar |
|---|---|---|
| 1 | [Basics of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information). Compará un bit 75/25 y un qubit con amplitudes √3/2 y 1/2. | Explicar por qué medir en una base con iguales frecuencias no prueba equivalencia de estados. |
| 2 | [Quantum Safe Academy, Orientation](https://www.ibm.com/services/quantum-safe). Dibujá una conexión con certificado y un JWT firmado. | Separar autenticación de servidor, acuerdo de claves, cifrado de datos y firma del token. |
| 3 | Academy, Foundation y [estándares NIST](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved). | Clasificar ML-KEM (203) como encapsulación para establecer un secreto, ML-DSA (204) y SLH-DSA (205) como firmas. Explicar por qué un KEM no firma certificados. |
| 4 | [Cuestionario](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=37). Ejecutá la entrevista ficticia con Bob y diagramá límites de confianza. | Identificar un tramo interno, un tercero y una dependencia de custodia sin dueño confirmado. |
| 5 | [Diagnóstico](diagnostico.md). Conciliá manifiesto, versión resuelta y llamada en código. | Entregar una ficha con evidencia y una hipótesis pendiente por activo. |
| 6 | [Laboratorio Explorer](explorer.md). Si falta acceso, hacé la revisión manual del mismo Java. | Comparar la lista esperada con el resultado real o marcar el análisis automatizado pendiente. |
| 7 | Diseñá piloto para firma de artefactos. Identificá quién firma, quién verifica y qué versiones coexisten. | Matriz de compatibilidad, tamaños de firma, latencia p95, rechazo de firmas inválidas y procedimiento de reversión probado en laboratorio. |
| 8 | Simulá 15 minutos ante un comité de riesgo. | Presentar una página con alcance, brechas, costo estimado por fase, responsables, riesgos residuales y decisión solicitada. |

## Defensa del caso

Explicá cómo Shor afectaría RSA y ECC con una computadora cuántica suficientemente capaz. Distinguí el riesgo de descifrado futuro de tráfico capturado hoy del riesgo futuro de falsificación de firmas. Para AES y hash, analizá parámetros y uso por separado. No extrapolés el impacto de Shor.

Ejercicio de priorización con supuestos ficticios. Un archivo requiere 10 años de confidencialidad y migrarlo llevaría 3. Con un horizonte hipotético de amenaza de 8 años, 10 + 3 supera 8. Investigá primero cómo se protege la clave del archivo. Repetí con 15 años y documentá cómo cambia la decisión. El horizonte es un escenario, no una predicción.

Presupuestá por separado descubrimiento, validación manual, cambios, pruebas y operación. Calculá horas por perfil × tarifa más licencias e infraestructura. Expresá incertidumbre con un rango y explicitá dependencias de proveedores. Proponé un piloto acotado con criterio de salida antes de escalar.
