# 🚀 Guía Rápida de Inicio

## Instalación de Dependencias

```bash
pip install tkinter pillow graphviz
```

**Instalar Graphviz en el sistema:**
- Ubuntu/Debian: `sudo apt-get install graphviz`
- Windows: Descargar de https://graphviz.org/download/
- macOS: `brew install graphviz`

## Archivos Creados

### Interfaces Gráficas
1. **gui_tkinter.py** - Interfaz simple con A*
   - Visualización del mapa
   - Controles de simulación
   - Generación de PDFs
   - Ideal para grabar GIFs básicos

2. **gui_tkinter_advanced.py** - Interfaz avanzada con A*, DFS y BFS
   - Selección de algoritmos
   - Comparación de rendimiento
   - Interfaz más elaborada
   - Mejor para demostraciones completas

### Clases de Algoritmos
3. **class_SearchAlgorithms.py** - Implementación de DFS y BFS
   - Clase DFS
   - Clase BFS
   - ComparisonTable para comparar algoritmos

### Scripts de Ejemplo
4. **ejemplo_comparacion.py** - Script para comparar algoritmos
5. **README_GUI.md** - Documentación completa

## Ejecución Rápida

### Opción 1: Interfaz Simple (Solo A*)
```bash
cd "Inteligencia_Artificial/Primer Parcial/Proyecto"
python gui_tkinter.py
```

### Opción 2: Interfaz Avanzada (A*, DFS, BFS)
```bash
cd "Inteligencia_Artificial/Primer Parcial/Proyecto"
python gui_tkinter_advanced.py
```

### Opción 3: Comparación por Consola
```bash
cd "Inteligencia_Artificial/Primer Parcial/Proyecto"
python ejemplo_comparacion.py
```

## Para Grabar GIF

### Recomendaciones:

1. **Software de Grabación:**
   - **Windows**: ScreenToGif (gratuito)
   - **macOS**: Kap (gratuito)
   - **Linux**: Peek (gratuito)
   - **Multiplataforma**: OBS Studio

2. **Configuración Óptima:**
   - Velocidad: 200-300ms (ajustar con el slider)
   - Resolución: 1400x800 (tamaño de la ventana)
   - FPS: 15-30 para el GIF

3. **Flujo de Grabación:**
   ```
   1. Abre la interfaz
   2. Ajusta velocidad a 250ms
   3. Inicia la grabación de pantalla
   4. Click en "Iniciar"
   5. Espera a que termine la simulación
   6. Detén la grabación
   7. Exporta como GIF
   ```

## Uso de las Interfaces

### Controles Principales:

- **▶ Iniciar**: Comienza la simulación automática
- **⏸ Pausar**: Pausa/reanuda la ejecución
- **⟲ Reiniciar**: Vuelve al estado inicial
- **→ Paso**: Avanza un paso a la vez
- **Slider de Velocidad**: Controla la velocidad (50-500ms)

### Generar PDFs:

Los botones de PDF generan árboles de decisión que muestran:
- Nodos explorados por el algoritmo
- Valores g, h, f (para A*)
- El camino final seleccionado

Archivos generados:
- `human_key.pdf`
- `human_key_temple.pdf`
- `human_key_temple_portal.pdf`
- `octopus_key.pdf`
- `octopus_key_temple.pdf`
- `octopus_key_temple_portal.pdf`

## Comparar Algoritmos

En la **interfaz avanzada**:

1. Selecciona un algoritmo (A*, DFS, BFS)
2. Click en "Iniciar"
3. Observa las diferencias
4. Click en "Reiniciar"
5. Selecciona otro algoritmo
6. Compara resultados

O usa el botón **"📊 Comparar Algoritmos"** para ver estadísticas.

## Diferencias Entre Interfaces

| Característica | gui_tkinter.py | gui_tkinter_advanced.py |
|---------------|----------------|------------------------|
| Algoritmos | Solo A* | A*, DFS, BFS |
| Selector de algoritmo | ❌ | ✅ |
| Comparación | ❌ | ✅ |
| Interfaz | Simple, clara | Elaborada, moderna |
| Ideal para | GIFs rápidos | Demostraciones completas |
| Tamaño | 1400x800 | 1500x850 |

## Solución de Problemas

### Error: "No module named 'tkinter'"
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

### Error al generar PDFs
- Verifica que Graphviz esté instalado
- Añade Graphviz al PATH del sistema
- Reinicia la terminal

### Imágenes no se cargan
- Verifica que todos los archivos .png estén en la carpeta
- Los archivos necesarios:
  - human.png
  - octopus.png
  - temple.png
  - temple_destroid.png
  - portal.png
  - key.png
  - two_keys.png

## Ejemplos de Uso

### Grabar un GIF Completo:
```
1. python gui_tkinter_advanced.py
2. Selecciona "A*"
3. Ajusta velocidad a 250ms
4. Inicia grabación de pantalla
5. Click "Iniciar"
6. Cuando termine, click "Reiniciar"
7. Selecciona "DFS"
8. Click "Iniciar"
9. Cuando termine, click "Reiniciar"
10. Selecciona "BFS"
11. Click "Iniciar"
12. Detén grabación
```

### Generar Todos los PDFs:
```python
python gui_tkinter.py
# En la interfaz:
# 1. Click "Iniciar"
# 2. Espera que termine
# 3. Click "Todos los PDFs"
```

### Comparación Rápida:
```bash
python ejemplo_comparacion.py
# Muestra comparación en consola
```

## Personalización

### Cambiar Velocidad por Defecto:
En `gui_tkinter.py` o `gui_tkinter_advanced.py`, línea ~20:
```python
self.speed = 200  # Cambiar a 100, 300, etc.
```

### Cambiar Posiciones:
Líneas ~23-27:
```python
self.TEMPLE = (10, 2)
self.KEY = (7, 13)
self.PORTAL = (10, 9)
self.HUMAN_START = (7, 2)
self.OCTOPUS_START = (13, 11)
```

### Cambiar Mapa:
Edita `board1.txt` con valores:
- 0: Montaña (intransitable)
- 1: Tierra
- 2: Agua
- 3: Arena
- 4: Bosque

## Recursos Adicionales

- **README_GUI.md**: Documentación completa
- **class_SearchAlgorithms.py**: Código fuente de DFS/BFS
- **ejemplo_comparacion.py**: Ejemplos de uso de la API

## Contacto y Soporte

Si encuentras problemas:
1. Verifica que todas las dependencias estén instaladas
2. Asegúrate de estar en el directorio correcto
3. Revisa que todos los archivos .png estén presentes
4. Comprueba que Graphviz esté en el PATH

¡Disfruta grabando tu GIF! 🎥
