# Connect Four - Minimax vs Alpha-Beta

Implementación y comparación de los algoritmos Minimax y Alpha-Beta para Connect Four.

---

# Video 

[![Ver video](https://img.youtube.com/vi/lqyoMQJ1RY4/0.jpg)](https://youtu.be/lqyoMQJ1RY4)

## 📋 Estructura del Proyecto

```
Connect-Four/
│
├── assets/                    # Carpeta para archivos generados (CSVs, PNGs)
├── game_board.py              # Lógica del tablero y reglas del juego
├── evaluation.py              # Función de evaluación heurística
├── minimax.py                 # Task 2.1: Algoritmo Minimax puro
├── alpha_beta.py              # Task 2.2: Algoritmo Alpha-Beta
├── performance.py             # Task 2.3: Comparación de rendimiento
├── main.py                    # Programa principal con menú interactivo
├── resultados.ipynb           # Notebook Jupyter con análisis completo
├── requirements.txt           # Dependencias del proyecto
└── .gitignore                 # Archivos ignorados por Git
```

---

## 🚀 Instalación

```powershell
# Instalar dependencias
pip install -r requirements.txt
```

---

## 💻 Uso

### Opción 1: Jupyter Notebook (RECOMENDADO)

```powershell
jupyter notebook resultados.ipynb
```

El notebook incluye:
- ✅ Comparaciones detalladas Task 2.1, 2.2 y 2.3
- ✅ Gráficos visuales de rendimiento
- ✅ Análisis en múltiples escenarios
- ✅ Todos los resultados se guardan en `assets/`

### Opción 2: Programa Principal

```powershell
python main.py
```

**Menú interactivo:**
1. **IA vs Agente Aleatorio** - Demuestra que la IA sabe ganar consistentemente contra oponente aleatorio
2. **Jugar contra la IA** - Tú vs la IA (intenta ganarle usando Alpha-Beta)
3. **Salir**

> **Nota:** Para análisis completo de Task 2.1, 2.2 y 2.3 con gráficos y comparaciones detalladas, usa el notebook (Opción 1).

---


