# Generador seguro de contraseñas

- **Integrantes:** [nombres]
- **Fecha:** [fecha de entrega]

## Objetivo
Generar contraseñas según la longitud y los tipos de caracteres que elija el usuario.

## Funcionalidades
- Menú para generar, ver el resumen de la sesión o salir
- Usa funciones, tuplas, listas, diccionarios y bucles
- Longitud de 8 a 32, con validación
- Mayúsculas, minúsculas, números y símbolos (mínimo dos tipos)
- Indicador de fortaleza: débil, media o fuerte

## Ejecución
`python generador.py`

## Diagramas
Casos de uso y arquitectura: carpeta `diagramas/`.

### Diagrama de flujo
```mermaid
flowchart TD
    A([Inicio]) --> B[Mostrar menú]
    B --> C{Opción}
    C -->|3| Z([Fin])
    C -->|2| R[Mostrar resumen]
    R --> B
    C -->|Otra| B
    C -->|1| D[Pedir longitud]
    D --> E{¿Entre 8 y 32?}
    E -->|No| D
    E -->|Sí| F[Elegir tipos]
    F --> G{¿Dos o más?}
    G -->|No| F
    G -->|Sí| H[Generar contraseña]
    H --> I{¿Incluye todos los tipos?}
    I -->|No| H
    I -->|Sí| J[Mostrar clave y fortaleza]
    J --> B
```

## Limitación
Proyecto educativo: la generación pseudoaleatoria no es criptográficamente segura.
