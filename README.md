# Sovereign Warfare: Framework de Red Team Autónomo (Showcase)

> **Este es un repositorio de demostración. El código base es propietario. Para auditorías o entrevistas técnicas, comparto fragmentos bajo NDA.**

Este showcase describe principios de diseño y ejemplos reducidos de componentes. No contiene el framework propietario ni implementaciones operativas de sus capacidades.

## Arquitectura

- **Doctrina Fail-Closed:** si la evidencia o el contexto no alcanzan un umbral de certeza, el sistema se detiene o no valida el hallazgo. La ausencia de información no se interpreta como permiso para continuar.
- **Tactical Memory:** conserva lecciones y patrones observados para evitar repetir trabajo y ayudar a distinguir resultados conocidos. El ejemplo incluido es únicamente una estructura en memoria.
- **War Room:** concepto de observabilidad en tiempo real para mostrar el estado del flujo, decisiones y evidencia relevante a operadores autorizados. Este repositorio no incluye una consola funcional.

## Flujo de alto nivel

El pipeline procesa información de una API autorizada, analiza los datos recibidos y somete posibles hallazgos a un filtro de validación. La evidencia resultante se representa con un hash SHA-256 para facilitar la comprobación de integridad. El diagrama está en [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Stack tecnológico

- Python
- Docker
- LLMs: llama.cpp / OpenAI
- SHA-256
- APIs REST

La mención de tecnologías describe el stack del proyecto; este showcase no contiene credenciales ni configuración de conexión.

## Métricas de calidad declaradas

Según las métricas reportadas por el proyecto:

- Más de **59 pruebas automatizadas** bajo un enfoque TDD.
- **0 advertencias** en la auditoría de scripts.
- Clasificación **HEALTHY** en su propio sistema de inspección.

Estas cifras son declaraciones del proyecto y no han sido verificadas de forma independiente en este repositorio.

## Ejemplos seguros

- [`snippets/tactical_memory_example.py`](snippets/tactical_memory_example.py): deduplicación ilustrativa de patrones en memoria.
- [`snippets/critic_engine_example.py`](snippets/critic_engine_example.py): validación conservadora de un objeto JSON de evidencia.

Ambos fragmentos usan datos locales de ejemplo; no se conectan a servicios ni realizan acciones contra sistemas.

## Uso responsable

Cualquier evaluación de seguridad debe contar con autorización explícita y un alcance definido. Los ejemplos de este repositorio son educativos y no sustituyen controles operativos, revisión humana ni procedimientos de autorización.
