# Crypto Lab · Descubrimiento criptográfico y transición poscuántica

Este laboratorio tiene **fines didácticos**. Simula una empresa que firma y custodia documentos ficticios. Sirve para comparar lo que distintas herramientas descubren con lo que sabemos que existe en cada componente. No contiene datos de clientes ni está diseñado para producción.

[Ground Truth y criterios de evaluación](ground-truth/README.md) · [48 casos en CSV](ground-truth/ground-truth-v0.1.csv) · [Guías por herramienta](../tools-evaluations/README.md)

## Primera práctica

Desde la raíz del repositorio, entra en `labs`. Ejecuta los ejemplos de forma independiente. Las pruebas generan claves efímeras y solo muestran resultados. Se probaron con JDK 21, Node.js 23 y Python 3.12 con cryptography 48.0.0.

```sh
cd labs
java projects/java/SignatureService.java
node projects/node/documents.cjs
python3 -m venv /tmp/crypto-lab-venv
/tmp/crypto-lab-venv/bin/python -m pip install -r projects/python/requirements.txt
/tmp/crypto-lab-venv/bin/python projects/python/check.py
```

| Proyecto | Qué observar | Estado inicial |
|---|---|---|
| [Java](projects/java/SignatureService.java) | DOC01 y DOC02 firman, verifican y rechazan un documento modificado. Observa el proveedor JCA. | Ejecutado |
| [Node.js](projects/node/documents.cjs) | DOC05 comprueba tres IV y el rechazo de una etiqueta GCM modificada. | Ejecutado |
| [Python](projects/python/check.py) | DOC03, DOC04, DOC06, PQC01 y PQC02 comprueban vectores de hash, datos asociados, encapsulación y firma. | Ejecutado |
| [Go](projects/go/main.go) | Con Go 1.24 ejecuta `go run projects/go/main.go`. El cliente verifica el servidor temporal en loopback. Es un paso previo a NET02, falta la identidad del cliente. | Pendiente de ejecución |

**Ejercicio**. Analiza solo `labs/projects/java` con una herramienta del [catálogo](../tools-evaluations/quantum_safe/tools-to-explore.md). Guarda su versión, configuración y salida fuera del objetivo. Comprueba si distingue los dos esquemas de firma y si recupera los parámetros de PSS. Contrasta después con DOC01 y DOC02. Encontrar RSA sin identificar la operación de firma es un resultado parcial.

## Arquitectura objetivo

El siguiente flujo describe la plataforma que se quiere simular. La primera entrega contiene pruebas independientes y plantillas de infraestructura. Todavía no hay una aplicación distribuida integrada.

```mermaid
flowchart LR
  U[Cliente] -->|TLS| N[Nginx Ingress]
  N --> A[Autenticación y JWT]
  A --> D[Documentos]
  D --> H[Hash Python]
  D --> F[Firma Java]
  F --> S[SoftHSM y PKCS11]
  D --> C[Cifrado Node.js]
  C --> V[Vault]
  C --> P[PVC de documentos]
  D --> B[PostgreSQL y copias]
  D -->|mTLS| G[Servicio Go]
  F --> Q[Firma poscuántica]
  I[PKI y cert-manager] --> N
  I --> G
```

El usuario inicia sesión y recibe un JWT. Al subir una factura, el sistema calcula su hash, firma el documento y cifra su contenido. El volumen conserva el objeto cifrado y PostgreSQL registra metadatos. Al descargarlo, se comprueba la autenticidad del cifrado y se verifica la firma. Cada paso requiere evidencia propia.

**Pregunta clave de DOC07**. Si AES-256-GCM protege la factura y RSA-OAEP protege su clave de datos, ¿qué habría que migrar? El inventario debe enlazar la factura con la clave de datos envuelta y la clave RSA que la protege. Un listado plano de algoritmos pierde esa relación.

## Infraestructura para las prácticas

- [Compose](compose.yaml) ejecuta programas de una sola vez. Desde `labs`, valida con `docker compose config -q` y ejecuta con `docker compose up --build`. Revisa los códigos de salida con `docker compose ps -a`. Solo se ha validado la configuración. El [Dockerfile](projects/python/Dockerfile) usa el directorio Python como contexto para excluir el inventario.
- [Kubernetes](infra/kubernetes/storage.yaml) define un namespace, PVC, ConfigMap y Job. En un clúster local desechable con StorageClass predeterminada, el Job comprueba los montajes y crea un marcador vacío. No demuestra cifrado en reposo, rotación ni persistencia de documentos cifrados.
- [Terraform](infra/terraform/main.tf) declara S3 y KMS para inspección estática de IAC01. Usa `terraform fmt -check infra/terraform`. No ejecutes apply. No se ha creado infraestructura cloud.

Para la práctica opcional de Kubernetes usa exclusivamente un clúster de laboratorio nuevo. Comprueba el contexto antes de crear el secreto ficticio.

```sh
kubectl config current-context
kubectl create namespace crypto-lab
kubectl -n crypto-lab create secret generic lab-demo --from-literal=demo=synthetic
kubectl apply -f infra/kubernetes/storage.yaml
kubectl -n crypto-lab wait --for=condition=complete job/storage-check --timeout=120s
```

## Plan de ampliación

1. **Aplicaciones**. Integrar los ejemplos como servicios, añadir login, tokens, webhook y protección de claves de datos.
2. **Despliegue**. Añadir Nginx, PostgreSQL, almacenamiento persistente, Helm, permisos por ServiceAccount, NetworkPolicies y perfiles de cifrado de etcd.
3. **Confianza**. Incorporar CA raíz e intermedia, cert-manager, Vault Transit, SoftHSM y mTLS. Comparar configuración y negociación efectiva.
4. **Cadena de suministro**. Comparar SBOM y CBOM, dependencias transitivas, binarios estáticos, imágenes y firmas OCI. Correlacionar trazas sin registrar secretos.
5. **Transición**. Comparar V1 clásica, V2 híbrida con autenticación clásica y V3 con firma poscuántica y verificación histórica. Registrar lo que siga pendiente en cada versión.
6. **Evaluación continua**. Repetir tras renovar certificados, rotar claves o cambiar de proveedor. Contrastar inventarios y documentar cambios con evidencia.

Mantén las muestras históricas fuera de los servicios. Usa únicamente claves de laboratorio. Excluye del análisis `ground-truth/`, documentación, informes y resultados de otras herramientas para evitar que el propio solucionario genere hallazgos.
