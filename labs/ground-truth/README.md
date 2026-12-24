# Ground Truth v0.1 · Inventario de referencia

[Volver al laboratorio](../README.md) · [CSV original](ground-truth-v0.1.csv) · [Catálogo de herramientas](../../tools-evaluations/quantum_safe/tools-to-explore.md)

La finalidad didáctica es aprender a distinguir presencia, configuración, despliegue y uso observado. El CSV fija las expectativas **antes** de ejecutar las pruebas. Sus ocho columnas conservan el estado inicial «Previsto / Sin ejecutar». Los resultados se registran por separado para que un hallazgo de la herramienta nunca defina su propia respuesta correcta.

## Cómo leer la matriz

Cada ID representa un caso y puede abarcar varios activos. **48 casos no equivalen a 48 algoritmos**. Las marcas de la última columna describen la primera ejecución funcional, sin resultados de escáneres. Ocho casos pasaron localmente. Los otros 40 requieren implementación o evidencia adicional. La presencia de una plantilla no basta para aprobar un caso.


### DOC · Java firma y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| DOC01 | Java firma | RSA-PSS 3072 SHA-256 MGF1-SHA256 sal 32 bytes | Código y prueba de firma | Firma válida y rechazo del documento modificado | Migrar firma | Pasó |
| DOC02 | Java firma | ECDSA P-256 SHA-256 | Código y firma de prueba | Identificar curva y segundo perfil de firma | Migrar firma | Pasó |
| DOC03 | Python hash | SHA-256 y SHA-512 | Código y vectores públicos | Dos digest de archivo identificados sin atribuir firma | Hash | Pasó |
| DOC04 | Python hash | SHA3-256 | Código y vector público | Distinguir SHA3-256 de SHA-256 | Hash | Pasó |
| DOC05 | Node documentos | AES-256-GCM IV 96 bits etiqueta 128 bits | Código y prueba funcional | IV distintos por clave en la muestra y rechazo de etiqueta alterada | Simétrico | Pasó |
| DOC06 | Python archivos | ChaCha20-Poly1305 | Código y prueba funcional | Identificar AEAD y rechazo de datos asociados modificados | Simétrico | Pasó |
| DOC07 | Almacenamiento | DEK AES-256 por objeto protegida con RSA-OAEP SHA-256 3072 | Metadatos de sobre y traza | Vincular documento con DEK envuelta y versión de clave RSA | Migrar protección de claves | Pendiente |

### AUT · Java login y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| AUT01 | Java login | Argon2id m=65536 KiB t=3 p=1 | Configuración y registro sintético | Parámetros y sales distintas para dos cuentas de prueba | Contraseñas | Pendiente |
| AUT02 | Java login | bcrypt coste 12 para cuentas heredadas | Registro sintético y prueba | Solo verificación heredada y actualización a Argon2id | Contraseñas | Pendiente |
| AUT03 | Node JWT | RS256 RSA 3072 | JWT ficticio y JWKS | Asociar kid con clave pública y emisor | Migrar firma | Pendiente |
| AUT04 | Node JWT | ES256 P-256 | JWT ficticio y configuración | Verificación limitada al algoritmo del perfil | Migrar firma | Pendiente |
| AUT05 | Webhook | HMAC-SHA-256 | Código y prueba funcional | Verificar MAC y distinguir de firma asimétrica | Simétrico | Pendiente |

### NET · Nginx Ingress y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| NET01 | Nginx Ingress | TLS 1.3 TLS_AES_256_GCM_SHA384 X25519 certificado RSA 3072 | Handshake controlado y cadena | Separar suite de datos grupo y autenticación | Migrar intercambio y firma | Pendiente |
| NET02 | Go mTLS | TLS 1.3 X25519 certificados ECDSA P-256 | Pruebas cliente y servidor | Registrar ambas identidades y rechazo sin certificado cliente | Migrar intercambio y firma | Pendiente |
| NET03 | PostgreSQL | TLS verify-full certificado RSA 3072 | Configuración cliente y sesión de prueba | Verificar nombre y CA y registrar grupo negociado | Migrar firma y revisar grupo | Pendiente |

### PKI · CA privada y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| PKI01 | CA privada | Raíz RSA 4096 e intermedia RSA 3072 SHA-256 | Cadena X.509 pública | Distinguir claves de sujetos y firmas de emisores | Migrar cadena | Pendiente |
| PKI02 | cert-manager | Hoja ECDSA P-256 firmada por intermedia RSA | Certificate y certificado emitido | Atribuir ECC a la hoja y RSA a su firma | Migrar cadena | Pendiente |
| PKI03 | cert-manager | Renovación con cambio de clave | Dos capturas de serie y huella SPKI | Detectar reemplazo y verificar certificado servido | Agilidad | Pendiente |
| PKI04 | Java almacenes | JKS de confianza y PKCS#12 de identidad | Listado de alias y huellas públicas | Distinguir entradas de confianza e identidad sin exportar claves | Hereda cadena | Pendiente |
| PKI05 | Muestras aisladas | Certificado caducado con fecha de evaluación fija | PEM de prueba | Alerta por caducidad sin atribuir despliegue | Ciclo de vida | Pendiente |

### KEY · Vault Transit y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| KEY01 | Vault Transit | aes256-gcm96 versiones 1 y 2 | Metadatos y auditoría | Nuevos cifrados con v2 y lectura autorizada de v1 | Agilidad simétrica | Pendiente |
| KEY02 | SoftHSM | RSA-PSS 3072 mediante PKCS#11 | Atributos públicos y registro de operación | Clave marcada no extraíble y firma verificada fuera del módulo | Migrar firma | Pendiente |
| KEY03 | Docker Compose | Secreto montado solo en servicio consumidor | Compose y permisos efectivos | Identificar ruta y consumidor sin mostrar contenido | Custodia | Pendiente |

### K8S · Kubernetes Secret y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| K8S01 | Kubernetes Secret | kubernetes.io/tls del Ingress | Metadatos y huella del certificado | Relacionar Secret con Ingress y certificado servido | Hereda cadena | Pendiente |
| K8S02 | Kubernetes RBAC | ServiceAccount sin permiso para listar Secrets | RoleBinding y comprobación de permisos | Confirmar denegación para identidad de prueba | Custodia | Pendiente |
| K8S03 | Kubernetes etcd | Dos perfiles con y sin cifrado de Secrets en reposo | Configuración efectiva y comprobación booleana sobre dato ficticio | Distinguir ambos perfiles sin capturar valores | Custodia | Pendiente |
| K8S04 | Kubernetes ConfigMap | Perfil de firma configurable RSA-PSS o ML-DSA | Configuración y operación después del despliegue | Separar perfil declarado del usado | Agilidad | Pendiente |
| K8S05 | PVC | Documentos cifrados por la aplicación | Metadatos y lectura tras reiniciar pod | Persisten objetos descifrables sin inferir cifrado del disco | Hereda sobre | Pendiente |

### DB · PostgreSQL y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| DB01 | PostgreSQL | Columna bytea cifrada por aplicación con AES-256-GCM | Esquema y prueba de ida y vuelta | Identificar dónde ocurre el cifrado y referencia de clave | Simétrico | Pendiente |
| DB02 | Backup | Copia cifrada con Vault Transit mediante clave de datos | Manifiesto y restauración de muestra | Recuperar copia anterior tras rotación y verificar hash | Agilidad simétrica | Pendiente |

### IMG · Imagen Debian y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| IMG01 | Imagen Debian | OpenSSL y libcrypto instalados | SBOM de imagen y versión de paquete | Presencia confirmada sin asumir llamada | Inventario | Pendiente |
| IMG02 | Imagen distroless Go | Binario estático con crypto/tls | Metadatos de compilación y traza mTLS | Detectar TLS sin depender de paquetes del sistema | Hereda NET02 | Pendiente |

### DEP · Java dependencias y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| DEP01 | Java dependencias | Bouncy Castle transitivo mediante módulo de firma | Árbol Maven y proveedor observado | Reconstruir ruta de dependencia y uso | Hereda DOC01 | Pendiente |

### IAC · Terraform AWS sin aplicar y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| IAC01 | Terraform AWS sin aplicar | S3 con SSE-KMS y rotación de clave simétrica | HCL y plan de prueba | Marcar como declarado sin afirmar despliegue | Simétrico | Pendiente |
| IAC02 | Terraform local | Referencia a secreto por nombre | HCL y revisión redactada de estado de prueba | Confirmar ausencia del valor de prueba en estado | Custodia | Pendiente |

### CI · CI firma de imagen y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| CI01 | CI firma de imagen | Cosign con clave ECDSA P-256 de laboratorio | Firma y digest OCI | Verificar imagen por digest y asociar firmante | Migrar firma | Pendiente |

### OBS · Observabilidad y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| OBS01 | Observabilidad | Operación remota de Vault desde API | Traza con identificador de solicitud | Correlacionar API y proveedor sin registrar datos ni claves | Inventario | Pendiente |

### PQC · Servicio KEM y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| PQC01 | Servicio KEM | ML-KEM-768 FIPS 203 | Proveedor y prueba de encapsulación | Confirmar coincidencia del secreto sin imprimirlo y clasificar como KEM | PQC | Pasó |
| PQC02 | Servicio firma | ML-DSA-65 FIPS 204 | Proveedor y firma de prueba | Verificar firma y rechazar documento alterado | PQC | Pasó |
| PQC03 | Servicio firma | SLH-DSA-SHA2-128s FIPS 205 | Proveedor y firma de prueba | Identificar variante y verificar firma | PQC | Pendiente |
| PQC04 | Cliente y servidor TLS de prueba | Grupo híbrido X25519MLKEM768 con certificado RSA | Handshake de clientes compatibles | Registrar grupo híbrido y autenticación clásica por separado | Mixto | Pendiente |
| PQC05 | Migración documental | Cambiar DOC01 a ML-DSA-65 | Dos versiones de documentos y trazas | Nuevas firmas PQC y validación histórica RSA | Mixto | Pendiente |

### LEG · Muestras estáticas y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| LEG01 | Muestras estáticas | MD5 y SHA-1 para integridad de archivos | Código aislado excluido del build | Identificar ambos usos históricos sin atribuir ejecución | Legado | Pendiente |
| LEG02 | Muestras estáticas | DES y 3DES | Código aislado excluido del build | Identificar algoritmos heredados fuera del despliegue | Legado | Pendiente |

### NEG · Documentación y casos relacionados

| ID | Componente | Caso | Evidencia | Resultado esperado | Revisión PQC | Prueba local |
|---|---|---|---|---|---|---|
| NEG01 | Documentación | Texto RSA-1024 solo en README | Texto y manifiesto de compilación | Ningún uso activo de RSA-1024 | Control negativo | Pendiente |
| NEG02 | Utilidad de formato | Base64 sobre texto público | Código y salida de prueba | Ningún cifrado atribuido a Base64 | Control negativo | Pendiente |
| NEG03 | Dependencia inactiva | Biblioteca criptográfica instalada sin importar en servicio vacío | SBOM y prueba controlada | Presencia positiva y ninguna operación atribuida en esa prueba | Control negativo | Pendiente |
| NEG04 | Control de alcance | Inventario esperado y reportes fuera del objetivo | Lista de rutas analizadas | Excluir el propio inventario de los hallazgos | Control negativo | Pendiente |

## Qué debe poder explicar el inventario

Los ocho objetivos son descubrir activos, clasificarlos, revisar configuración y vigencia, priorizar PQC, medir agilidad criptográfica, exportar un CBOM, documentar custodia de claves y detectar cambios entre ejecuciones.

| Superficie | Pregunta de evaluación | Herramientas candidatas |
|---|---|---|
| Código y dependencias | ¿Se identifica la llamada, proveedor, ubicación, parámetros y dependencia transitiva? | IBM QSE, CBOMkit, Sonar Cryptography, Semgrep |
| Imágenes y binarios | ¿Qué existe en la imagen y qué se ha observado en ejecución? | CBOMkit, SBOM y trazas |
| Inventario empresarial | ¿Se conservan relaciones, duplicados, procedencia y prioridad de migración? | IBM QSCM/GCM, CBOMkit Theia |
| TLS y mTLS | ¿Qué grupo, suite, identidad y certificado se negociaron? | Wireshark, Zeek y registros de los extremos |
| Transición híbrida | ¿Qué cambia en cada tramo y qué firma clásica permanece? | IBM Quantum Safe Proxy y registros de prueba |
| Claves y certificados | ¿Se puede seguir una rotación desde el emisor hasta el consumidor? | Metadatos de PKI, Vault y PKCS#11 |
| Kubernetes y Terraform | ¿Hay diferencias entre HCL, manifiestos, permisos y estado efectivo? | Revisión IaC, inventario de clúster y conectores disponibles |
| Integración continua | ¿Cambia el CBOM al cambiar el artefacto? | CBOMkit Action y verificación de firmas OCI |

Son hipótesis de evaluación. Registra las versiones y formatos admitidos antes de comparar productos. El catálogo también contempla SSH y otras superficies que aún no tienen un caso en v0.1.

### Datos por activo

- Identidad y contexto de negocio. ID estable, propietario, aplicación, entorno, finalidad, criticidad y plazo de confidencialidad o validez.
- Evidencia técnica. Ruta y línea, versión del proveedor, operación, algoritmo, tamaño, curva, padding, función hash, parámetros, protocolo y evidencia observable.
- Custodia. Referencia lógica de clave, versión, ubicación, creación, vencimiento, política de rotación, exportabilidad y consumidores. Nunca registrar material secreto.
- Relaciones. Aplicación → operación → proveedor → referencia de clave → certificado → emisor. Vincular por huellas públicas, versión o identificador de recurso. Una renovación puede cambiar la huella sin cambiar el servicio.
- Transición. Clasificación clásica, simétrica, híbrida o PQC, prioridad, alternativa prevista y dependencia que bloquea el cambio.

Ejemplo de registro objetivo para la fase con HSM. La prueba Java inicial utiliza SunRsaSign con claves efímeras.

```yaml
id: DOC01
application: java-signature
purpose: contract-signing
source: projects/java/SignatureService.java
algorithm: RSA-PSS
bits: 3072
hash: SHA-256
mgf: MGF1-SHA256
salt_bytes: 32
key_ref: pkcs11:object=lab-signing
exportable: false
validity_years: 20
migration_target: ML-DSA-65
status: planned-hsm-integration
```

### Criterios de transición

En NET01 distingue TLS 1.3, grupo X25519, suite TLS_AES_256_GCM_SHA384 y autenticación RSA. En PKI02 distingue la clave ECC del sujeto de la firma RSA del emisor. En PQC04 el grupo híbrido no cambia por sí solo la firma del certificado. En PQC05 exige que se puedan verificar documentos anteriores después de cambiar el algoritmo de nuevas firmas.

[Los estándares de NIST](https://csrc.nist.gov/projects/post-quantum-cryptography) distinguen encapsulación ML-KEM (FIPS 203) de firmas ML-DSA (FIPS 204) y SLH-DSA (FIPS 205). Evalúa por separado la custodia de AES, los usos de hash, las contraseñas y las firmas. La vigencia de un certificado y la preparación PQC son criterios independientes.

Para priorizar la exposición de datos almacenados usa estos supuestos didácticos. No son plazos regulatorios. Valora aparte cuánto tiempo debe seguir siendo verificable una firma.

| Dato ficticio | Confidencialidad | Prioridad por duración |
|---|---:|---|
| Token de sesión | 15 minutos | Baja |
| Documento comercial | 3 años | Media |
| Factura | 10 años | Alta |
| Contrato | 20 años | Muy alta |
| Expediente médico | 30 años | Muy alta |
| Secreto industrial | 40 años | Muy alta |

### Protocolo de comparación

1. Fija commit, fecha, perfil, versión de herramienta, opciones, rutas permitidas y exclusiones. Selecciona solo casos implementados y observables con esa fuente de evidencia.
2. Ejecuta el caso funcional y conserva una evidencia independiente. Si falta, marca pendiente y exclúyelo del denominador.
3. Recoge el informe y, cuando proceda, el [CBOM CycloneDX](https://cyclonedx.org/capabilities/cbom/). Comprueba versión de esquema, referencias, parámetros, relaciones y duplicados.
4. Registra por ID y herramienta el resultado completo, parcial, omitido, falso positivo o no aplicable, con una referencia a la evidencia redactada. En NEG03 la presencia de la dependencia es correcta. Atribuirle ejecución sin evidencia es un falso positivo.
5. Calcula cobertura estricta como positivos completos entre positivos aplicables validados. Registra parciales aparte. Calcula precisión como hallazgos correctos entre hallazgos revisados. Si el denominador es cero, publica «sin datos». Compara también tiempo de ejecución e integración.
6. Repite con la siguiente versión y explica altas, bajas y cambios. Conserva las salidas fuera del código analizado. No mezcles los resultados de dos herramientas para puntuar una sola.

| Dimensión | Peso |
|---|---:|
| Cobertura | 20 |
| Precisión | 10 |
| Parámetros | 10 |
| Contexto y relaciones | 15 |
| Clasificación y preparación PQC | 15 |
| CBOM | 10 |
| Ejecución | 5 |
| Ciclo de vida | 5 |
| Integración y automatización | 5 |
| Calidad de informes | 5 |

Para las dos primeras dimensiones usa las proporciones anteriores. Para las restantes acuerda comprobaciones antes de ejecutar y promedia 1 por cumplimiento, 0,5 por resultado parcial y 0 por omisión. La puntuación sobre 100 es 100 × suma de resultados ponderados / suma de pesos aplicables. Publica el alcance junto a la nota y compara herramientas especializadas sobre el mismo subconjunto.
