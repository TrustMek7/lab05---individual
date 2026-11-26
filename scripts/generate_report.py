from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
EVID = ROOT / "docs" / "evidencias"
OUTPUT = ROOT / "docs" / "informes" / "Guia_05_CUSILAYME_JOSE.docx"
SOURCE = OUTPUT if OUTPUT.exists() else ROOT / "docs" / "plantilla-lab.docx"
doc = Document(SOURCE)

def set_cell(table, row, col, value):
    table.cell(row, col).text = value

meta = doc.tables[0]
set_cell(meta, 1, 1, "Tecnolog\u00edas de Informaci\u00f3n y Sociedad")
set_cell(meta, 2, 1, "Hello, Quantum World: superposici\u00f3n y entrelazamiento")
set_cell(meta, 3, 1, "05")
set_cell(meta, 3, 3, "2026")
set_cell(meta, 3, 5, "2026-B")
set_cell(meta, 4, 1, "26/11/2026")
set_cell(meta, 4, 3, "15:30")
set_cell(meta, 5, 0, "INTEGRANTE (s):\nCusilayme Garc\u00eda Jos\u00e9 Luis")
set_cell(meta, 6, 0, "DOCENTE(s):\nM.Sc. Ing. Robert E. Arisaca M.")

def clear_cell(cell):
    tc = cell._tc
    for child in list(tc):
        if child.tag.endswith("}p"):
            tc.remove(child)

def add_para(cell, text, bold=False, italic=False, center=False, size=12):
    p = cell.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(5)
    run = p.add_run(text)
    run.bold, run.italic = bold, italic
    run.font.name, run.font.size = "Arial", Pt(size)
    return p

def section(cell, title):
    add_para(cell, title, bold=True, size=12)

def add_image(cell, filename, caption, width=5.8):
    path = EVID / filename
    if not path.exists():
        return
    p = cell.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(2), Pt(1)
    p.add_run().add_picture(str(path), width=Inches(width))
    c = cell.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after = Pt(7)
    r = c.add_run(caption)
    r.italic, r.font.name, r.font.size = True, "Arial", Pt(10)

# SOLUCION Y RESULTADOS: retain the template heading row and use only its body cell.
solution = doc.tables[1].cell(1, 0)
clear_cell(solution)
section(solution, "Objetivo")
add_para(solution, "Implementar un programa cu\u00e1ntico Hello World para estudiar la superposici\u00f3n de un qubit y preparar un estado Bell mediante entrelazamiento. Se ejecutan los circuitos en una simulaci\u00f3n local y en un QPU IBM, y se contrastan las distribuciones de mediciones [1], [2]. El c\u00f3digo fuente y los materiales reproducibles est\u00e1n disponibles en el repositorio del proyecto [4].")

section(solution, "Entorno de trabajo y organizaci\u00f3n")
add_para(solution, "El cuaderno se ejecut\u00f3 con Python 3.11.4 y el entorno virtual .venv. Versiones registradas en la sesi\u00f3n: Qiskit 2.6.2, qiskit-ibm-runtime 0.50.1, Jupyter 1.1.1, python-dotenv 1.2.4 y matplotlib 3.11.2. Las dependencias se declaran en requirements.txt. La clave IBM se lee desde .env mediante IBM_QUANTUM_TOKEN y la instancia desde IBM_QUANTUM_INSTANCE; .env est\u00e1 excluido en .gitignore y no se imprime ni incorpora al informe.")
add_para(solution, "El proyecto contiene hello_quantum.ipynb para el desarrollo y las salidas ejecutadas, hello_quantum.py como alternativa de ejecuci\u00f3n, requirements.txt, .env.example y las carpetas docs/evidencias y docs/informes.")
add_image(solution, "vscode-estructura.png", "Figura 1. Estructura del proyecto observada en el explorador de VS Code.")
add_image(solution, "vscode-kernel-python.png", "Figura 2. Int\u00e9rprete seleccionado: Python 3.11.4 del entorno .venv.")

section(solution, "Construcci\u00f3n de los circuitos")
add_para(solution, "El primer circuito inicia en |0\u27e9, aplica H y mide. Como H|0\u27e9=(|0\u27e9+|1\u27e9)/\u221a2, las probabilidades ideales de ambos resultados son 1/2. El segundo circuito aplica H al qubit de control y luego CX(control=0, objetivo=1), obteniendo |\u03a6+\u27e9=(|00\u27e9+|11\u27e9)/\u221a2. La medici\u00f3n conjunta ideal presenta correlaci\u00f3n perfecta: solo 00 o 11 [2], [3].")
add_image(solution, "notebook-circuitos.png", "Figura 3. Celda ejecutada del notebook con la construcci\u00f3n y el dibujo de ambos circuitos.")
add_image(solution, "circuitos-superposicion-bell.png", "Figura 4. Diagramas de los circuitos: puerta H y secuencia H-CX.")

section(solution, "Simulaci\u00f3n local")
add_para(solution, "Se muestrearon 1024 shots con StatevectorSampler(seed=42). Para la superposici\u00f3n se obtuvieron 515 ceros y 509 unos (50.29 % y 49.71 %). Para Bell se obtuvieron 515 resultados 00 y 509 resultados 11 (50.29 % y 49.71 %), sin resultados 01/10. La peque\u00f1a diferencia respecto a 512/512 no contradice la probabilidad te\u00f3rica: es una fluctuaci\u00f3n de conteo en un n\u00famero finito de muestras. La ausencia de resultados discordantes es lo esperado en la simulaci\u00f3n ideal del circuito Bell.")
add_image(solution, "notebook-simulacion-local.png", "Figura 5. Salida de la simulaci\u00f3n local y conteos observados.")
add_image(solution, "resultados-simulador-y-qpu.png", "Figura 6. Resumen gr\u00e1fico de las distribuciones simuladas y medidas en hardware.")

section(solution, "Transpilaci\u00f3n y ejecuci\u00f3n en hardware")
add_para(solution, "La sesi\u00f3n carg\u00f3 la configuraci\u00f3n local con python-dotenv y se autentic\u00f3 mediante QiskitRuntimeService en ibm_quantum_platform. La selecci\u00f3n de backend devolvi\u00f3 ibm_fez. generate_preset_pass_manager adapt\u00f3 los circuitos a las puertas y restricciones del dispositivo y el primitive Sampler envi\u00f3 dos circuitos con 1024 shots cada uno. La celda termin\u00f3 correctamente; el identificador del trabajo se muestra en la evidencia del notebook y en el panel de IBM Quantum. Este flujo sigue el modelo de trabajo documentado por IBM [1].")
add_image(solution, "notebook-transpilacion-qpu.png", "Figura 7. Autenticaci\u00f3n, selecci\u00f3n del QPU y adaptaci\u00f3n ISA completadas.")
add_image(solution, "notebook-resultados-qpu.png", "Figura 8. Salida de una ejecuci\u00f3n QPU adicional registrada en el notebook.")
add_image(solution, "ibm-panel-trabajos.png", "Figura 9. Panel de IBM Quantum: trabajos con estado Completed y backends usados.")
add_image(solution, "ibm-histograma-mediciones.png", "Figura 10. Histograma web del circuito de superposici\u00f3n: 506 resultados 0 y 518 resultados 1.")

section(solution, "An\u00e1lisis de los resultados del hardware")
add_para(solution, "En la salida del notebook, el circuito de superposici\u00f3n obtuvo 506/1024 ceros (49.41 %) y 518/1024 unos (50.59 %). El desequilibrio observado es de 12 shots, equivalente a 1.17 puntos porcentuales entre las dos frecuencias; por tanto, la distribuci\u00f3n experimental concuerda estrechamente con el valor ideal de 50 % por estado. El histograma de IBM mostrado en la figura 10 refleja esa misma ejecuci\u00f3n.")
add_para(solution, "Para el estado Bell se registraron 513 resultados 00 (50.10 %), 454 resultados 11 (44.34 %), 20 resultados 01 (1.95 %) y 37 resultados 10 (3.61 %). La probabilidad emp\u00edrica total de resultados correlacionados (00+11) es 967/1024=94.43 %; los discordantes (01+10) suman 57/1024=5.57 %. Frente a la simulaci\u00f3n ideal, donde los discordantes son cero, estos eventos son compatibles con errores de puerta, lectura y decoherencia. La diferencia de frecuencia entre 00 y 11 (59 shots) tambi\u00e9n muestra que el dispositivo no reproduce exactamente el estado ideal en cada disparo; no debe atribuirse a una causa \u00fanica sin datos de calibraci\u00f3n.")
add_para(solution, "Las ejecuciones mostradas en las figuras 8 y 9 son trabajos reales independientes. No se deben mezclar sus conteos con el conjunto principal: cada trabajo tiene su propia muestra, y las variaciones aleatorias y el ruido de calibraci\u00f3n hacen que los histogramas cambien. La evidencia del panel confirma que los trabajos se completaron; el resultado num\u00e9rico que se analiza arriba corresponde a la salida del cuaderno (1024 shots por circuito).")
add_para(solution, "Alcance: la observaci\u00f3n de 00/11 en una sola base confirma correlaci\u00f3n en esa medici\u00f3n, pero no basta por s\u00ed sola para certificar experimentalmente el entrelazamiento. La inferencia te\u00f3rica de que el circuito prepara |\u03a6+\u27e9 se deriva de las puertas H y CX; una verificaci\u00f3n del estado real requerir\u00eda mediciones en m\u00faltiples bases, tomograf\u00eda o una prueba de Bell.")

# The template places the questionnaire title in row 2 and its body in row 3,
# where the original CONCLUSIONES label is preserved as the next section title.
questionnaire = doc.tables[1].cell(2, 0)
clear_cell(questionnaire)
def qa(question, answer):
    p = questionnaire.add_paragraph()
    p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(3), Pt(1)
    r = p.add_run(question)
    r.bold, r.font.name, r.font.size = True, "Arial", Pt(12)
    p = questionnaire.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent, p.paragraph_format.space_after = Inches(0.12), Pt(8)
    r = p.add_run(answer)
    r.font.name, r.font.size = "Arial", Pt(12)

# Recreate the requested template-like hierarchy: roman section heading,
# bold numbered prompts, and explanatory answer paragraphs underneath.
p = questionnaire.add_paragraph()
p.paragraph_format.space_after = Pt(8)
r = p.add_run("I.  CUESTIONARIO")
r.bold, r.font.name, r.font.size = True, "Arial", Pt(12)
qa("1. ¿Qué significa que un qubit esté en superposición?",
   "Significa que, antes de medirlo, su estado se describe como una combinación de las posibilidades |0⟩ y |1⟩. En este experimento la puerta H prepara (|0⟩+|1⟩)/√2, por lo que ambas tienen la misma probabilidad de aparecer. La medición no muestra las dos opciones a la vez: entrega un único resultado clásico por disparo. Al repetir muchas veces, las frecuencias permiten observar la distribución que estaba codificada en el estado cuántico.")
qa("2. ¿Cómo se obtiene el estado de Bell con las puertas H y CX?",
   "El circuito comienza en |00⟩. H sobre el primer qubit crea (|00⟩+|10⟩)/√2. Después, CX usa ese primer qubit como control: si la rama es |0⟩, el segundo no cambia; si es |1⟩, el segundo cambia de 0 a 1. El resultado es |Φ⁺⟩=(|00⟩+|11⟩)/√2. Por eso, al medir en la base computacional se esperan pares iguales, 00 o 11, y no 01 o 10 en el modelo ideal.")
qa("3. ¿Qué diferencia se observa entre la simulación y el procesador IBM?",
   "En la simulación ideal los resultados de Bell se limitan a 00 y 11. En el dispositivo real predominan esos mismos pares, pero también aparecen algunos 01 y 10. Esto muestra que el procesador reproduce la correlación prevista, aunque sus operaciones y mediciones no son perfectas. El ruido y los errores de lectura pueden convertir una parte pequeña de las mediciones en resultados discordantes.")
qa("4. ¿Qué significa ejecutar 1024 shots y por qué cambian los conteos?",
   "Un shot es una repetición del circuito desde su estado inicial hasta la medición; 1024 shots producen 1024 muestras. Las probabilidades se reflejan en frecuencias aproximadas, no en números exactos predeterminados. Por eso dos trabajos pueden tener conteos distintos. En el hardware también pueden influir los cambios de calibración y el ruido del dispositivo, aunque se use el mismo circuito y el mismo número de shots.")
qa("5. ¿Los resultados 00 y 11 prueban por sí solos el entrelazamiento?",
   "Muestran correlación en la base computacional, pero una sola base no basta para certificar experimentalmente el entrelazamiento: una distribución clásica también podría producir pares iguales. En esta práctica identificamos el estado Bell por la preparación teórica H-CX y observamos si el hardware conserva su correlación. Para comprobar el estado físico con mayor rigor habría que medir en varias bases, realizar tomografía o aplicar una prueba de Bell.")

conclusions = doc.tables[1].cell(3, 0)
# Keep the template's original CONCLUSIONES heading and append its content.
original_heading = conclusions.paragraphs[0]._p
for child in list(conclusions._tc):
    if child.tag.endswith("}p") and child is not original_heading:
        conclusions._tc.remove(child)
add_para(conclusions, "La experiencia permitió ver que la superposición no es solo una idea teórica: al repetir la medición del qubit preparado con H, los resultados se repartieron casi por igual entre 0 y 1, tal como se esperaba. En el circuito de dos qubits, la mayoría de las mediciones del procesador fueron pares iguales. Esto indica que la relación creada por H y CX se conservó en gran parte durante la ejecución real.")
add_para(conclusions, "La diferencia entre la simulación y el QPU ayuda a entender una característica importante de la computación cuántica actual: el circuito puede estar correctamente diseñado y, aun así, el dispositivo físico producir algunas mediciones inesperadas. Los resultados discordantes no significan que el programa haya fallado; muestran el efecto práctico del ruido y de las limitaciones de lectura del hardware.")
add_para(conclusions, "En conjunto, se alcanzó el objetivo del laboratorio: se programaron los circuitos, se observaron sus resultados en simulación y se ejecutaron en un computador cuántico IBM. La práctica también deja claro que observar pares correlacionados es una primera evidencia del comportamiento del estado Bell, mientras que demostrar el entrelazamiento experimentalmente requiere mediciones adicionales en otras bases.")

# IEEE-style bibliography with in-text numeric citations.
references = doc.tables[3].cell(1, 0)
clear_cell(references)
sources = [
    '[1] IBM Quantum, "Run your first circuit on hardware," IBM Quantum Documentation. [Online]. Available: https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/hello-world. [Accessed: Nov. 26, 2026].',
    '[2] IBM Quantum, "Basics of quantum information," IBM Quantum Learning. [Online]. Available: https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information. [Accessed: Nov. 26, 2026].',
    '[3] IBM Quantum, "QuantumCircuit class," Qiskit SDK API Reference. [Online]. Available: https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.QuantumCircuit. [Accessed: Nov. 26, 2026].',
    '[4] TrustMek7, "lab05---individual," GitHub repository. [Online]. Available: https://github.com/TrustMek7/lab05---individual. [Accessed: Nov. 26, 2026].',
]
for source in sources:
    p = references.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(source)
    r.font.name, r.font.size = "Times New Roman", Pt(12)

# Use the requested typeface consistently while preserving template colors,
# weights, alignments, borders, logos, and section shading.
def set_run_typeface(run):
    run.font.name = "Times New Roman"
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        from docx.oxml import OxmlElement
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn(f"w:{attr}"), "Times New Roman")

# Only set the typeface on report text authored for this document. Leave all
# template-provided labels, metadata fields, and original headings untouched.
for row_index in (1, 2):
    for p in doc.tables[1].cell(row_index, 0).paragraphs:
        for run in p.runs:
            set_run_typeface(run)
# Row 3 starts with the template's original CONCLUSIONES heading. Preserve it.
for p in doc.tables[1].cell(3, 0).paragraphs[1:]:
    for run in p.runs:
        set_run_typeface(run)
for p in doc.tables[3].cell(1, 0).paragraphs:
    for run in p.runs:
        set_run_typeface(run)

# Leave the instructor's feedback section untouched and empty, as required by the form.
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUTPUT)
print(f"Informe regenerado: {OUTPUT} | figuras: {len(doc.inline_shapes)}")
