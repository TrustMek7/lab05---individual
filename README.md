# Laboratorio 05 — Hello, Quantum World

Informe general del trabajo individual sobre superposición, entrelazamiento y ejecución de circuitos en un procesador cuántico IBM.

**Repositorio:** [TrustMek7/lab05---individual](https://github.com/TrustMek7/lab05---individual)

## Objetivo

Construir dos circuitos introductorios con Qiskit, observar sus distribuciones de medición en una simulación local y contrastarlas con una ejecución en hardware cuántico IBM. El primer circuito prepara un qubit en superposición mediante una puerta Hadamard. El segundo utiliza Hadamard y CNOT para preparar el estado de Bell \(|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt{2}\).

## Fundamento

Una puerta Hadamard transforma \(|0\rangle\) en una superposición con igual probabilidad de medir 0 o 1. La puerta CNOT invierte el qubit objetivo cuando el qubit de control vale 1. Aplicada después de Hadamard, genera una correlación entre los dos qubits: en el caso ideal, la medición del circuito Bell solo produce 00 o 11. La medición convierte el estado cuántico en una muestra clásica; los conteos aproximan las probabilidades y dependen del número de repeticiones [2], [3].

## Entorno y ejecución

- Python 3.11 y entorno virtual `.venv`.
- Dependencias principales: Qiskit, `qiskit-ibm-runtime`, Jupyter, `python-dotenv` y matplotlib.
- `hello_quantum.ipynb` contiene las celdas ejecutadas, resultados y análisis; `hello_quantum.py` permite ejecutar el flujo desde terminal.
- La credencial IBM se carga desde `.env`, que está excluido por `.gitignore`. Nunca publiques ese archivo ni pegues la API key en el código.
- La ejecución en hardware se realizó mediante `QiskitRuntimeService`, transpilación al ISA del backend y el primitive `Sampler`, siguiendo el flujo de IBM Quantum [1].

Para configurar una instalación local en Windows:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Completa `IBM_QUANTUM_TOKEN` y `IBM_QUANTUM_INSTANCE` en `.env`. Ejecuta localmente con `python hello_quantum.py` y, cuando la cuenta y la instancia IBM estén configuradas, con `python hello_quantum.py --hardware`. El cuaderno se abre con `python -m jupyter lab hello_quantum.ipynb`.

## Resultados de la simulación

Se usaron 1024 shots con una semilla fija. En superposición se obtuvieron 515 resultados 0 y 509 resultados 1. En el circuito Bell se obtuvieron 515 resultados 00 y 509 resultados 11, sin resultados discordantes. La diferencia pequeña entre los conteos se debe al muestreo finito; la simulación representa el circuito ideal.

![Resultados de simulación local](docs/evidencias/notebook-simulacion-local.png)

## Resultados del hardware y análisis

En el backend `ibm_fez`, la superposición produjo 506 ceros y 518 unos, una distribución cercana al 50/50 esperado. Para Bell se registraron 513 resultados 00, 454 resultados 11, 20 resultados 01 y 37 resultados 10. En conjunto, 94.43 % de las mediciones fueron pares iguales y 5.57 % fueron discordantes.

La mayoría de pares iguales muestra que el hardware conservó en gran medida la correlación creada por H-CX. Los casos 01 y 10, ausentes en la simulación ideal, son compatibles con errores de puerta, lectura y decoherencia. La distribución desigual entre 00 y 11 puede depender del ruido y de la calibración; no se atribuye a una sola causa sin datos adicionales. Las ejecuciones son probabilísticas y cada trabajo puede producir conteos distintos. Observar correlación en la base computacional no basta por sí solo para certificar experimentalmente el entrelazamiento; para ello se requerirían mediciones en varias bases, tomografía o una prueba de Bell.

![Resultados de simulación y hardware](docs/evidencias/resultados-simulador-y-qpu.png)

![Histograma de medición en IBM Quantum](docs/evidencias/ibm-histograma-mediciones.png)

![Trabajos completados en IBM Quantum](docs/evidencias/ibm-panel-trabajos.png)

## Conclusiones

La ejecución permitió recorrer el flujo completo de un programa cuántico: preparar los circuitos, comprobar su comportamiento ideal en simulación, adaptarlos a las restricciones del procesador y analizar mediciones reales. El hardware mostró la distribución equilibrada esperada para el qubit en superposición y mantuvo mayoritariamente los pares correlacionados del circuito Bell. Las diferencias frente a la simulación ilustran el efecto práctico del ruido en los dispositivos actuales. La evidencia de pares iguales es una observación de correlación; demostrar el entrelazamiento del estado físico requiere un protocolo de medición más completo.

## Archivos principales

```text
hello_quantum.ipynb       Notebook con celdas y salidas ejecutadas
hello_quantum.py          Programa ejecutable desde terminal
requirements.txt          Dependencias de Python
.env.example              Plantilla de variables; no contiene credenciales
docs/evidencias/          Capturas y figuras de la ejecución
docs/informes/             Informe final en DOCX y PDF
```

## Referencias

1. IBM Quantum, “Run your first circuit on hardware,” [IBM Quantum Documentation](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/hello-world).
2. IBM Quantum, “Basics of quantum information,” [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information).
3. IBM Quantum, [Qiskit `QuantumCircuit` API reference](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.QuantumCircuit).
4. TrustMek7, [lab05---individual, GitHub repository](https://github.com/TrustMek7/lab05---individual).

## Informe entregable

- [Informe final en Word](docs/informes/Guia_05_CUSILAYME_JOSE.docx)
- [Informe final en PDF](docs/informes/Guia_05_CUSILAYME_JOSE.pdf)
