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

## 12_53_portfolio_ga

Resuelve el problema de optimización de carteras con un algoritmo genético en DEAP, para dos instancias de 3 activos. Lo ejecuta con las semillas 1 a 10 y compara el riesgo con el óptimo.

Con Python 3.11, en Windows y desde `12_53_portfolio_ga`:

```
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python runs.py
venv\Scripts\python plots.py
```

`runs.py` tarda unos 3 minutos y escribe los resultados. `plots.py` crea las gráficas en `figures/`.

Autoría: `POP_GA_DEAP.py` es el código de clase del profesor Angel A. Juan, sin cambios. Solo se adapta la línea 9, el nombre del archivo de datos, y lo hace `runs.py` al ejecutarlo. `runs.py` y `plots.py` son añadidos.

Los datos proceden de [LINGO](https://www.lindo.com/downloads/LINGO_text/Chapter13.pdf) (`rpop_data_1.txt`) y [JuMP](https://jump.dev/JuMP.jl/stable/tutorials/nonlinear/portfolio/) (`rpop_data_2.txt`).

## 02a_random_greedy

Compara una heurística voraz y una búsqueda aleatoria para el problema de la mochila 0-1 en 10 instancias pequeñas de Pisinger (de 4 a 23 objetos). La búsqueda aleatoria se ejecuta con las semillas 1 a 10. Calcula el gap frente al óptimo y mide los tiempos.

Con Python 3.11, en Windows y desde `02a_random_greedy`:

```
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python knapsack.py
venv\Scripts\python plots.py
```

`knapsack.py` tarda menos de un minuto y escribe los resultados. `plots.py` crea las gráficas en `figures/`.

Autoría: en `knapsack.py`, las funciones `greedy_knapsack` (líneas 31-49) y `random_knapsack` (líneas 52-68) son código de clase del profesor Angel A. Juan, sin cambios. `read_instance` (líneas 17-28) adapta su lectura de datos de `Knapsack_GA.py`. El resto de `knapsack.py` y `plots.py` son añadidos.

Los datos son de [knapsack-01-instances](https://github.com/dnlfm/knapsack-01-instances/tree/main/pisinger_instances_01_KP).

## 12_45_knapsack_ga

Resuelve el problema de la mochila 0-1 de la turista (22 objetos, 400 dag) con un algoritmo genético. Lo ejecuta con las semillas 1 a 30 y compara el valor con el óptimo, 1030.

Con Python 3.11, en Windows y desde `12_45_knapsack_ga`:

```
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python runs.py
venv\Scripts\python plots.py
```

`runs.py` tarda unos segundos y escribe los resultados. `plots.py` crea las gráficas en `figures/`.

Autoría: `Knapsack_GA.py` es el código de clase del profesor Angel A. Juan, sin ninguna línea adaptada. `runs.py` y `plots.py` son añadidos.

Los datos, `tourist.txt`, son los del ejemplo de clase.

## 02b_cws_vrp

Resuelve el problema de rutas de vehículos con capacidad (VRP) con la heurística de ahorros de Clarke y Wright (CWS) en 33 instancias clásicas. Compara el coste con la tabla de Juan et al. (2011) y con la mejor solución conocida, y mide los tiempos.

Con Python 3.13 y desde `02b_cws_vrp`:

```
python -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/python run_all.py
venv/bin/python plots.py
```

En Windows, `venv\Scripts\python` en lugar de `venv/bin/python`. `run_all.py` tarda unos segundos y escribe `results.csv`. `plots.py` crea las gráficas en `figures/`. Con `cws_heuristic.py` se resuelve solo A-n80-k10, como en clase.

Autoría: `vrp_objects.py` y `vrp_visualization.py` son código de clase del profesor Angel A. Juan, sin cambios. `cws_heuristic.py` también es suyo, adaptado con ayuda de IA; las líneas cambiadas llevan la marca [D1] o [D4]. `run_all.py` y `plots.py` son añadidos.

Los datos, `vrp-data/`, son los de la carpeta de clase. `jors_table.csv` recoge tres columnas de la tabla 1 de:

> Juan, A. A., Faulín, J., Jorba, J., Riera, D., Masip, D. y Barrios, B. (2011). On the use of Monte Carlo simulation, cache and splitting techniques to improve the Clarke and Wright savings heuristics. *Journal of the Operational Research Society*, 62(6), 1085-1097.

## 03a_br

Compara una heurística voraz para la mochila 0-1 con su versión con biased randomization (BR), en una instancia de 50 objetos y capacidad 1000.

Con Python 3, sin instalar nada, y desde `03a_br`:

```
python bra_knapsack.py
```

La voraz da 2447 y la BR, con 1000 repeticiones, 2451. El código no fija semilla.

Autoría: `bra_knapsack.py` es el código de clase del profesor Angel A. Juan, sin cambios. Los datos, `knapPI_1_50_1000.csv`, son los de la carpeta de clase.
