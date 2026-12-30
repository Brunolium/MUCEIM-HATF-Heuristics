# MUCEIM-HATF-Heuristics

Código de las actividades de Heuristic Algorithms in Transport and Finance (MUCEIM, UPV). Una carpeta por actividad.

## 01a_portfolio

Calcula la frontera eficiente del problema básico de optimización de carteras para port1 a port5, con Pyomo y HiGHS. Compara el riesgo con el publicado (portef1 a portef5) y mide los tiempos.

Con Python 3.11, en Windows y desde `01a_portfolio`:

```
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python pop.py
venv\Scripts\python plots.py
```

`pop.py` tarda alrededor de un minuto y escribe los resultados. `plots.py` crea las gráficas en `figures/`.

Los datos son de la [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/portinfo.html) (Chang et al., 2000):

> Chang, T.-J., Meade, N., Beasley, J. E. y Sharaiha, Y. M. (2000). Heuristics for cardinality constrained portfolio optimisation. *Computers & Operations Research*, 27, 1271-1302.

Las fuentes de las gráficas, Inconsolata y Source Serif 4, tienen licencia SIL OFL 1.1.
