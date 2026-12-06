# Arquitectura de alto nivel

Diagrama conceptual del flujo de información. La entrada representa una API autorizada y de solo lectura; no especifica endpoints ni mecanismos de acceso.

```mermaid
flowchart TD
    A["API autorizada<br/>solo lectura"] --> B["Ingesta de datos"]
    B --> C["Normalización<br/>y análisis con IA"]
    C --> D["Candidato a hallazgo"]
    D --> E{"Critic Engine<br/>¿evidencia suficiente?"}
    E -- "No: Fail-Closed" --> F["Detener validación<br/>o descartar candidato"]
    E -- "Sí" --> G["Preparar evidencia cruda<br/>con datos sensibles excluidos"]
    G --> H["Calcular SHA-256<br/>sobre la evidencia"]
    H --> I["Resultado verificable<br/>y registro de observabilidad"]
```

## Notas

- La ingesta se limita a fuentes autorizadas y a datos permitidos por el alcance acordado.
- El Critic Engine es una etapa de validación conservadora; un candidato no se convierte automáticamente en un hallazgo confirmado.
- El hash SHA-256 sirve para comprobar la integridad del contenido representado. No demuestra por sí solo la veracidad ni el origen de la evidencia.
- Antes de conservar evidencia, deben excluirse secretos y datos sensibles conforme a las políticas aplicables.
- El diagrama es ilustrativo y no describe detalles de implementación del framework propietario.
