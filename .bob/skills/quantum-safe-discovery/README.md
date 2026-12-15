# quantum-safe-discovery

Abrí la raíz del proyecto en Bob y comenzá una sesión nueva. [Documentación de skills de Bob](https://bob.ibm.com/docs/shell/features/skills). Para reutilizarlo copiá esta carpeta completa a .bob/skills/ del proyecto de destino. Para probar otros clientes usá .agents/skills/ o .claude/skills/ respectivamente. La integración interactiva en cada cliente queda pendiente de validación.

Pedí «Prepará el alcance de Quantum Safe para una API ficticia» o «Resume the cryptographic inventory interview». El modelo dirige la entrevista. El script local solo valida, guarda y exporta registros. Usá únicamente entradas previamente saneadas. No hay detector automático de secretos. El script no requiere red y el asistente sigue sujeto a las condiciones de procesamiento del cliente de IA.

## Operación

Desde la raíz definí S como en la [guía rápida](../../../README.md). Ejecutá python3 "$S" seguido de una operación e ID. El ID admite letras ASCII, números, guion y guion bajo.

- init caso crea assessments/caso/state.json y rechaza IDs existentes. --demo carga datos ficticios.
- resume caso muestra alcance, pendientes y próxima pregunta. Leé también state.json para recuperar el detalle.
- save caso recibe el JSON completo por stdin conservando updated_at de la última lectura. Ejemplo local tras editar una copia saneada fuera del repositorio, python3 "$S" save caso < /ruta/privada/revision.json. Evitá ediciones concurrentes.
- validate caso comprueba catálogo, referencias y evidencia. export caso regenera solo las salidas derivadas. Reservá este directorio para el script. Código 0 indica éxito, 1 error de datos o archivo, 2 argumentos inválidos.

## Registro v1

Ver [ejemplo completo](../../../fixtures/expected/state.json). Campos de texto salvo indicación. Fechas AAAA-MM-DD y updated_at ISO UTC. assessment incluye scope, environments y exclusions (listas de alias para los dos últimos), language es/en, status active/paused/complete, domains pending/reviewed/excluded con reasons por exclusión y next_question_id o null. history conserva fecha, ID, referencia previa y motivo de corrección.

assets usa asset_id único incluyendo el entorno si se repite el componente. scope_status in/excluded, review_status pending/partial/complete. source_refs y routes son listas. Para QSE agregar repository, revision, language y compatibility. dependencies vincula dos IDs por finalidad. uses contiene una lista answers por operación. evidence_status admite verified con reviewed booleano verdadero, fecha y fuente, declared, conflicting con lista de fuentes, unknown con valor null y not_applicable con motivo. Para unknown o conflicting abrir una acción open con el ID de pregunta en gap y el mismo activo. Cerrar como closed al resolver. Responsable desconocido queda por asignar.

Se cuentan 35 campos por uso conocido, incluidos pendientes salvo omisiones justificadas. Una entrevista completa exige un uso registrado, todas sus preguntas tratadas y revisión complete. Si aún no se identificaron usos, la cobertura de evidencia puede subestimar el trabajo restante. N/D indica denominador cero. La revisión de suficiencia de fuentes y motivos es humana.
