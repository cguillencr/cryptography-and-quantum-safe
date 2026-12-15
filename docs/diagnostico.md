# Diagnóstico documental de activos y bibliotecas

Trabajá con material autorizado y redactado. Usá alias estables por entorno. Para cada conclusión registrá fuente, fecha, responsable y qué sigue sin comprobarse.

1. Trazá el camino desde consumidor hasta respaldo y recuperación. Cruzá inventario declarado, repositorios y despliegues. Si una API usa un balanceador, registrá por separado los dos tramos y sus terminaciones. Preguntá por VPN internas, dispositivos, servicios administrados y entornos de recuperación.
2. Para cada build compará la dependencia solicitada con la resuelta y la distribuida. En Java usá pom.xml, árbol de dependencias y artefacto. En Node revisá package.json y package-lock.json. En Python revisá pyproject.toml, lock y metadatos del entorno desplegado. Identificá dependencias transitivas, proveedores nativos y versiones incluidas por el sistema operativo.
3. Asociá cada biblioteca con una operación concreta mediante referencias de código y configuración aprobadas. Un SBOM lista componentes. Un CBOM describe activos criptográficos y relaciones. La presencia de un paquete solo acredita su presencia. Registrá aparte si se ejecuta y qué proveedor efectivo se selecciona.
4. Separá algoritmo de firma del certificado, intercambio de claves de la sesión y cifrado de contenido. Para JWT distinguí emisor de verificador. Para respaldos AES documentá cómo el KMS protege la clave de datos. Si hay dos versiones incompatibles conservá ambas fuentes y pedí al responsable evidencia del build realmente desplegado.
5. Clasificá la siguiente revisión y acordá quién cerrará cada incógnita. Una declaración de soporte PQC del proveedor requiere confirmar versión, configuración, interoperabilidad y calendario. Un resultado vacío requiere revisar cobertura y exclusiones.

## Ejemplo resuelto

| Evidencia ficticia | Conclusión permitida | Próxima acción |
|---|---|---|
| [Firma.java](../fixtures/java/Firma.java) solicita SHA256withRSA | La fuente solicita verificación RSA con SHA-256. JCA es una interfaz. | Desarrollo confirma JDK, proveedor, tamaño de clave y build activo. QSE para el código. |
| Documento del emisor declara RSA | Firma externa declarada | Proveedor confirma opciones y coexistencia de verificadores. |
| Diagrama muestra VPN interna | Algoritmo y extremos pendientes | Operaciones aporta perfil redactado y dueño. |
| Inventario dice AES-256 | Falta conocer protección de la clave | Equipo de custodia aporta cadena de envoltura y recuperación. |

Para cerrar un hallazgo exigí evidencia revisada, responsable y fecha. Para cerrar el alcance documentá también activos excluidos, fuentes ausentes y dependencias sin respuesta. Evitá interpretar porcentaje de entrevista como garantía de seguridad.
