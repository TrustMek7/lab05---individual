"""Hello Quantum: superposición, entrelazamiento y ejecución opcional en IBM QPU."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from dotenv import load_dotenv
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

load_dotenv(Path(__file__).with_name(".env"))


def crear_circuitos() -> tuple[QuantumCircuit, QuantumCircuit]:
    """Prepara dos circuitos: H para superposición y H-CX para un estado Bell."""
    superposicion = QuantumCircuit(1, name="superposicion")
    superposicion.h(0)
    superposicion.measure_all()

    entrelazamiento = QuantumCircuit(2, name="entrelazamiento")
    entrelazamiento.h(0)
    entrelazamiento.cx(0, 1)
    entrelazamiento.measure_all()

    return superposicion, entrelazamiento


def mostrar_resultados(nombres: tuple[str, str], resultados: list[dict[str, int]], shots: int) -> None:
    print("\n¡Hello, Quantum World!\n")
    for nombre, counts in zip(nombres, resultados, strict=True):
        print(f"{nombre} ({shots} ejecuciones):")
        for estado, cantidad in sorted(counts.items()):
            print(f"  |{estado}>: {cantidad:4d} ({cantidad / shots:.1%})")
        print()

    print("Interpretación:")
    print("  • Superposición: H prepara |0> y |1> con probabilidades cercanas a 50 %. ")
    print("  • Entrelazamiento: H seguido de CX prepara un estado Bell; se esperan 00 y 11.")
    print("  • En un QPU real puede haber desviaciones por ruido y errores de medición.")


def ejecutar_local(circuitos: tuple[QuantumCircuit, QuantumCircuit], shots: int) -> list[dict[str, int]]:
    sampler = StatevectorSampler(seed=42)
    resultado = sampler.run(list(circuitos), shots=shots).result()
    return [pub.data.meas.get_counts() for pub in resultado]


def ejecutar_ibm(circuitos: tuple[QuantumCircuit, QuantumCircuit], shots: int) -> tuple[list[dict[str, int]], str, str]:
    from qiskit.transpiler import generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService
    from qiskit_ibm_runtime.executor_sampler import Sampler

    token = os.getenv("IBM_QUANTUM_TOKEN")
    if not token:
        raise RuntimeError("Falta IBM_QUANTUM_TOKEN en el archivo .env del proyecto.")

    servicio = QiskitRuntimeService(
        channel="ibm_quantum_platform",
        token=token,
        instance=os.getenv("IBM_QUANTUM_INSTANCE") or None,
    )
    backend = servicio.least_busy(simulator=False, operational=True, min_num_qubits=2)
    gestor = generate_preset_pass_manager(backend=backend, optimization_level=1)
    circuitos_isa = gestor.run(list(circuitos))

    sampler = Sampler(mode=backend)
    trabajo = sampler.run(circuitos_isa, shots=shots)
    print(f"QPU: {backend.name}")
    print(f"ID del trabajo IBM Quantum: {trabajo.job_id()}")
    resultado = trabajo.result()
    counts = [pub.data.meas.get_counts() for pub in resultado]
    return counts, backend.name, trabajo.job_id()


def main() -> None:
    parser = argparse.ArgumentParser(description="Hello World de computación cuántica con Qiskit.")
    parser.add_argument("--shots", type=int, default=1024, help="Número de mediciones por circuito (default: 1024).")
    parser.add_argument("--hardware", action="store_true", help="Ejecuta ambos circuitos en un QPU real de IBM Quantum.")
    args = parser.parse_args()

    if args.shots < 1:
        parser.error("--shots debe ser un entero mayor que cero")

    circuitos = crear_circuitos()
    if args.hardware:
        if not os.getenv("IBM_QUANTUM_TOKEN"):
            parser.error("Falta IBM_QUANTUM_TOKEN en el archivo .env del proyecto.")
        try:
            resultados, _, _ = ejecutar_ibm(circuitos, args.shots)
        except Exception as error:
            from qiskit_ibm_runtime.accounts.exceptions import AccountNotFoundError

            if isinstance(error, AccountNotFoundError):
                parser.error(
                    "Qiskit no pudo autenticar con IBM. Revisa IBM_QUANTUM_TOKEN en el .env local."
                )
            raise
    else:
        resultados = ejecutar_local(circuitos, args.shots)

    mostrar_resultados(("Superposición (1 qubit)", "Entrelazamiento (2 qubits)"), resultados, args.shots)


if __name__ == "__main__":
    main()
