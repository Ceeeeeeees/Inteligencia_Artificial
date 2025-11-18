# Interfaz Tkinter - Simulador de Agentes Inteligentes

## Descripción
Interfaz gráfica para visualizar el funcionamiento de agentes inteligentes que resuelven mapas usando el algoritmo A*.

## Características

### Visualización
- **Mapa interactivo**: Visualización en tiempo real del tablero con diferentes tipos de terreno
- **Agentes animados**: Human y Octopus con sprites personalizados
- **Elementos del juego**: Llave, Templo, Portal

### Controles de Simulación
- **▶ Iniciar**: Comienza la simulación automática
- **⏸ Pausar**: Pausa/reanuda la simulación
- **⟲ Reiniciar**: Reinicia la simulación desde el inicio
- **→ Paso**: Ejecuta la simulación paso a paso
- **Control de velocidad**: Slider para ajustar la velocidad de animación (50-500ms)

### Generación de PDFs
- **PDF Humano**: Genera los árboles de decisión del agente humano
- **PDF Pulpo**: Genera los árboles de decisión del agente pulpo
- **Todos los PDFs**: Genera todos los árboles de decisión

Los PDFs muestran:
- Posiciones exploradas
- Valores g (costo desde el inicio)
- Valores h (heurística al objetivo)
- Valores f (g + h)

### Panel de Información
- Log en tiempo real de eventos
- Estadísticas de cada agente (posición, pasos, estado)
- Información de progreso

## Requisitos

```bash
pip install tkinter pillow graphviz
```

También necesitas tener instalado Graphviz en tu sistema:
- **Windows**: Descarga desde https://graphviz.org/download/
- **Linux**: `sudo apt-get install graphviz`
- **Mac**: `brew install graphviz`

## Uso

### Ejecutar la interfaz

```bash
cd "Inteligencia_Artificial/Primer Parcial/Proyecto"
python gui_tkinter.py
```

### Flujo recomendado para grabar GIF

1. **Inicia la aplicación**
2. **Ajusta la velocidad** con el slider (recomendado: 200-300ms para GIFs)
3. **Presiona "Iniciar"** para comenzar la simulación
4. **Observa** cómo los agentes:
   - Van primero a la llave (🔑)
   - Luego destruyen el templo (🏛)
   - Finalmente llegan al portal (🌀)
5. **Genera PDFs** cuando quieras ver los árboles de decisión
6. **Reinicia** para volver a grabar

### Consejos para grabación de GIF

1. **Velocidad óptima**: 200-300ms entre pasos
2. **Modo paso a paso**: Usa el botón "→ Paso" para control total
3. **Pantalla limpia**: La interfaz está diseñada para verse bien en grabaciones
4. **Pause estratégico**: Usa pause para explicar momentos clave

## Estructura del Código

```
gui_tkinter.py
├── AgentSimulatorGUI (clase principal)
│   ├── initialize_game() - Inicializa mapas y agentes
│   ├── create_widgets() - Crea la interfaz
│   ├── draw_map() - Dibuja el mapa en canvas
│   ├── calculate_paths() - Calcula rutas con A*
│   ├── start_simulation() - Inicia simulación
│   ├── update_agents() - Actualiza posiciones
│   └── generate_pdf_*() - Genera árboles de decisión
```

## Colores del Mapa

- 🟤 **Marrón oscuro**: Tierra (costo variable)
- 🔵 **Azul**: Agua (costo variable)
- 🟡 **Arena**: Arena (costo variable)
- 🟢 **Verde**: Bosque (costo variable)
- ⚫ **Negro**: Montaña (intransitable)

## Costos por Agente

### Humano
- Tierra: 1
- Agua: 2
- Arena: 3
- Bosque: 4
- Montaña: ∞ (intransitable)

### Pulpo
- Agua: 1
- Bosque: 3
- Tierra: 4
- Montaña/Arena: ∞ (intransitable)

## Algoritmo A*

El algoritmo A* utiliza:
- **g(n)**: Costo desde el inicio hasta el nodo n
- **h(n)**: Heurística (distancia Manhattan) desde n hasta el objetivo
- **f(n) = g(n) + h(n)**: Función de evaluación total

La heurística Manhattan se calcula como:
```
h(n) = |x2 - x1| + |y2 - y1|
```

## Archivos Generados

Al presionar los botones de PDF se generarán:
- `human_key.pdf` - Humano hacia la llave
- `human_key_temple.pdf` - Humano de llave a templo
- `human_key_temple_portal.pdf` - Humano de templo a portal
- `octopus_key.pdf` - Pulpo hacia la llave
- `octopus_key_temple.pdf` - Pulpo de llave a templo
- `octopus_key_temple_portal.pdf` - Pulpo de templo a portal

## Solución de Problemas

### Las imágenes no se cargan
Asegúrate de que todos los archivos PNG estén en el mismo directorio:
- human.png
- octopus.png
- temple.png
- temple_destroid.png
- portal.png
- key.png
- two_keys.png

### Error al generar PDFs
1. Verifica que Graphviz esté instalado
2. Asegúrate de que esté en el PATH del sistema
3. Reinicia la terminal después de instalar Graphviz

### La simulación va muy rápido/lento
Ajusta el slider de velocidad (valores más altos = más lento)

## Personalización

### Cambiar posiciones iniciales
Modifica en `gui_tkinter.py`:
```python
self.TEMPLE = (10, 2)
self.KEY = (7, 13)
self.PORTAL = (10, 9)
self.HUMAN_START = (7, 2)
self.OCTOPUS_START = (13, 11)
```

### Cambiar mapa
Edita el archivo `board1.txt` con valores:
- 0: Montaña
- 1: Tierra
- 2: Agua
- 3: Arena
- 4: Bosque

## Créditos

Proyecto desarrollado para el curso de Inteligencia Artificial.
Algoritmos: A* (con soporte futuro para DFS y BFS)
