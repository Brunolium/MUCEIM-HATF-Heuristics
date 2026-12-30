# MUCEIM-HATF-Heuristics

Código de las actividades de Heuristic Algorithms in Transport and Finance (MUCEIM, UPV). Una carpeta por actividad.

## 01a_portfolio

Frontera eficiente del problema básico de optimización de carteras para port1 a port5, con Pyomo y HiGHS. Compara el riesgo con el publicado (portef1 a portef5) y mide los tiempos.

Con Python 3.11, desde `01a_portfolio` (en Windows):

```
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python pop.py
venv\Scripts\python plots.py
```

- `pop.py` tarda alrededor de un minuto. Escribe `results.txt` y `frontier1.txt` a `frontier5.txt`.
- `plots.py` lee esos archivos y crea las gráficas en `figures/`.

Datos: [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/portinfo.html), J. E. Beasley. Fuentes de las gráficas: Inconsolata y Source Serif 4, licencia SIL OFL 1.1.
