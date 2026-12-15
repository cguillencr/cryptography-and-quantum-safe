# Primer laboratorio local de IBM Quantum Safe Explorer 2.x

Plan para macOS. Usá solo la muestra Java. No se incluyen binarios, licencias ni resultados simulados de Explorer.

1. **Comprobar equipo.** Revisá [requisitos de la versión](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=quantum-safe-explorer-overview). La ficha 2.x cita un mínimo de 8 núcleos y 16 GB de RAM. Verificá versión de macOS, arquitectura y requisitos de Java de tu paquete. Desde Terminal podés consultar `sw_vers`, `uname -m`, `sysctl -n hw.physicalcpu` y `sysctl -n hw.memsize` (bytes).
2. **Obtener el paquete.** Desde [Passport Advantage según IBM](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer) descargá la versión autorizada. Si no tenés acceso, solicitá habilitación al administrador y practicá con la revisión documental. Para actualizar, consultá las instrucciones de desinstalación previa.
3. **Probar la CLI.** Desde la raíz del repo guardá la ruta de la muestra con el primer comando. Extraé el ZIP de la CLI fuera del repositorio, manteniendo sus dependencias juntas. En la misma terminal entrá en la carpeta de cli.sh. Revisá la licencia al primer uso. Comprobá en la ayuda que tu versión admite los parámetros del ejemplo antes del último comando.

~~~sh
MUESTRA="$PWD/fixtures/java"
# Cambiá esta ruta por el directorio extraído
cd "/ruta/local/de/la/cli" || exit 1
./cli.sh -h
./cli.sh -i "$MUESTRA" -l .java
~~~

4. **Validar.** Localizá el informe indicado por la CLI y la opción de CBOM de la versión instalada. Registrá versión, alcance, archivos procesados y errores. Buscá la referencia a Signature y SHA256withRSA de Firma.java. Si falta, revisá ruta, filtros, compatibilidad y classpath antes de concluir. Guardá resultados fuera de Git.
5. **Opcional en VS Code.** Seguí el instalador macOS de IBM para los componentes locales. En Extensions → Install from VSIX seleccioná quantum-safe-explorer.vsix del paquete. Abrí solo fixtures/java y compará con la CLI. Para retirar el laboratorio usá el desinstalador de la versión y eliminá la extensión desde VS Code.

Referencias de IBM para [CLI](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=cli-using-quantum-safe-explorer), [parámetros de ejemplo](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=integration-cli-scan-jenkins-file-sample) y [VSIX](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer-visual-studio-code-extension). Comandos de referencia pendientes de validar con el paquete licenciado.
