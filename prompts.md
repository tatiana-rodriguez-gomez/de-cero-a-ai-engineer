
# Prompts: antes y después con Gemini

## Prompt 1: resumir un artículo

**Antes:** resume este articulo: Diseño e implementación de un chart review 
para el proceso asistencial en radioterapia 

**Respuesta:** El artículo titulado **"Diseño e implementación de un chart review para el proceso asistencial en radioterapia"** (publicado en la *Revista Investigaciones y Aplicaciones Nucleares*, n.º 8, 2026) presenta el desarrollo de una herramienta interactiva para mejorar la seguridad del paciente y la trazabilidad en el servicio de radioterapia del S.E.S. Hospital Universitario de Caldas (Manizales, Colombia).

### Objetivo y Contexto

* **Problema:** La radioterapia integra complejas etapas clínicas, técnicas y dosimétricas en las que intervienen múltiples profesionales. Cuando la información está dispersa, resulta difícil detectar a tiempo inconsistencias entre la prescripción, la planificación y la entrega de la dosis.

* **Propósito:** Crear un sistema de revisión estructurada (*chart review*) que centralice las verificaciones antes, durante y después del tratamiento para fortalecer la cultura de seguridad del paciente.

### Metodología y Diseño

* **Base teórica:** La herramienta se diseñó en **Microsoft Excel** tomando como referencia los reportes internacionales **TG-100** (gestión del riesgo) y **TG-275** (revisión física de planes y registros) de la *American Association of Physicists in Medicine* (AAPM), adaptando sus recomendaciones a la realidad operativa y recursos del hospital.

* **Modalidades cubiertas:**
* **Radioterapia de Haz Externo (EBRT):** Revisiones organizadas en tres etapas (inicial —idealmente antes de la primera fracción y máximo antes de la tercera—, cada 5 fracciones durante el tratamiento, y final dentro de los 5 días hábiles posteriores al cierre).

* **Braquiterapia de Alta Tasa de Dosis (HDR):** Enfocada principalmente en procedimientos ginecológicos con fuentes de iridio-192, adaptando las revisiones al esquema por aplicaciones independientes (antes de la primera aplicación, en cada aplicación y al finalizar la última).

* **Segmentación por roles:** La interfaz cuenta con botones de navegación que dirigen a listas de chequeo específicas según las responsabilidades de cada perfil: **oncólogo radioterapeuta, físico médico, tecnólogo en radioterapia y personal de enfermería**, evitando la duplicidad de tareas.

### Resultados Principales

* **Interfaz interactiva y descriptiva:** Además de registrar si un ítem "aplica" o "no aplica", la herramienta incluye descripciones del propósito de cada verificación para evitar que se convierta en un llenado mecánico.

* **Semáforo de cumplimiento:** Calcula automáticamente el porcentaje de avance y clasifica el estado de la revisión en: **Óptimo** (100%), **Alerta** (95% - 99%), **Crítico** (<95%) o **No aplica**.

* **Módulo de control mensual:** Permite consolidar la trazabilidad de todos los pacientes que inician y finalizan tratamiento en el mes, exigiendo justificar mediante códigos (interrupciones, eventos clínicos, deserción, esquemas prolongados, etc.) aquellos casos que no concluyen en el periodo esperado.

### Conclusiones

El *chart review* desarrollado logra traducir estándares internacionales complejos en una herramienta práctica, accesible y adaptada al flujo de trabajo institucional. Aunque no reemplaza el criterio clínico o técnico de los especialistas, estandariza el seguimiento y reduce el riesgo de omisiones, dependiendo su éxito a largo plazo del compromiso del equipo en el registro oportuno y completo de los datos.

**Después:** Soy la autora del artículo "Diseño e implementación de un chart review para el proceso asistencial en radioterapia", derivado de mi trabajo de grado en Ingeniería Física.

Quiero una explicación para personas que no son de física médica

Hazlo así:
Público: público en general
Formato: un párrafo de máximo 120 palabras
Incluye: el problema que se abordó, la metodología, los resultados principales y la conclusión.
Tono: formal y claro, en español - Colombia
No inventes datos: usa solo lo que aparece en el texto.

**Respuesta:** En los tratamientos contra el cáncer con radioterapia participan distintos profesionales y se genera abundante información clínica y técnica que, si queda dispersa, dificulta detectar errores a tiempo. Para resolver esto en el S.E.S. Hospital Universitario de Caldas, se adaptaron guías internacionales de seguridad (AAPM TG-100 y TG-275) a la rutina real del servicio mediante una herramienta interactiva en Microsoft Excel. Como resultado, se creó un sistema organizado por tipo de terapia, etapa del tratamiento y rol profesional (médico, físico médico, tecnólogo y enfermería), que incluye listas de chequeo, porcentajes de avance y control mensual de pacientes. Esta herramienta centraliza el seguimiento y fortalece la seguridad del paciente durante todo su proceso.

**Qué cambió:** Agregué el contexto (soy la autora del artículo), el público (público en general), el formato (un parrafo maximo de 120 palabras) y la instrucción de no inventar datos. La primera respuesta no era una resuesta tan clara y consisa como la que consegui en la segunda respuesta 

## Prompt 2: Entrevista para magister en física médica

**Antes:** Ayúdame a preparar una entrevista para un magíster en Física Médica sin usar tablas solo texto seguido. 

**Respuesta:** Preparar una entrevista para un **Magíster en Física Médica** requiere demostrar una base sólida en física y matemáticas junto con una clara vocación clínica e interdisciplinaria. Los comités de admisión buscan candidatos que entiendan que trabajarán en un entorno hospitalario crítico, donde el rigor técnico impacta directamente la seguridad del paciente.

**Preguntas frecuentes y cómo enfocarlas**

Cuando te pregunten sobre tu motivación, como por qué eliges Física Médica en lugar de física pura o ingeniería biomédica, conecta tu interés por la física fundamental con su impacto directo en la salud, destacando el puente entre la teoría de las radiaciones o las imágenes y su aplicación clínica. Respecto a tu perfil técnico y experiencia en programación, instrumentación o análisis de datos, menciona herramientas concretas como Python, MATLAB, C++, simulaciones Monte Carlo o procesamiento de imágenes, respaldándolas con proyectos previos aunque hayan sido en otras ramas.

Sobre tu conocimiento del campo y las áreas que más te interesan, menciona los tres pilares principales —radioterapia, radiodiagnóstico y medicina nuclear— e identifica una o dos que te atraigan, explicando brevemente por qué. Ante preguntas de ética y manejo de presión o errores en entornos de alta responsabilidad, enfócate en la cultura de seguridad, el doble chequeo, la trazabilidad de datos y el trabajo colaborativo con médicos, tecnólogos y enfermeros. Finalmente, respecto a tu proyección o tema de tesis, no necesitas llevar un proyecto cerrado, pero sí demostrar que conoces las líneas de investigación actuales del departamento o del hospital asociado.

**Conceptos técnicos clave para repasar**

Aunque no suele ser un examen oral exhaustivo, es habitual que te hagan una o dos preguntas conceptuales para medir tu intuición física. Asegúrate de tener frescos los mecanismos de interacción de la radiación con la materia —efecto fotoeléctrico, dispersión Compton y producción de pares— y en qué rangos de energía domina cada uno en tejidos biológicos. Repasa también las magnitudes dosimétricas para distinguir sin dudar entre exposición, kerma, dosis absorbida en Gray y dosis equivalente o efectiva en Sievert.

En el área de imagenología, domina los principios básicos de formación de imagen y sus compromisos fundamentales (resolución espacial frente a contraste, ruido y dosis al paciente) en rayos X, tomografía computarizada, resonancia magnética y medicina nuclear (PET/SPECT). Por último, ten presente el principio de protección radiológica ALARA y sus tres pilares prácticos: tiempo, distancia y blindaje.

**Preguntas inteligentes para hacerle al comité**

Al final de la entrevista, formular buenas preguntas demuestra madurez académica y compromiso. Puedes consultar cómo se articula la formación teórica del programa con las rotaciones o prácticas clínicas en hospitales, qué líneas de investigación tienen mayor actividad actualmente para proyectos de tesis, o si el programa cumple con estándares internacionales como los de la OIEA o la AAPM para facilitar una futura certificación o residencia clínica.

**Recomendaciones prácticas**

Prepara una presentación personal de unos 90 segundos donde resumas tu formación de pregrado, tus habilidades cuantitativas o computacionales y el motivo exacto por el que postulas a ese programa. Revisa previamente la planta docente para identificar al menos a dos profesores y leer el resumen de sus últimas publicaciones, de modo que puedas mencionar intereses afines de forma natural. Si vienes de física pura, ingeniería o matemáticas sin experiencia hospitalaria previa, enfatiza tu capacidad para modelar sistemas complejos, calibrar equipos y analizar incertidumbres.

**Después:** Actúa como un profesor del comité de admisión de un magíster en Física Médica de la Pontificia Universidad Católica de Chile.

Contexto: soy ingeniera física y desarrollé mi práctica en el área de Física Médica Hospitalaria en el SES Hospital Universitario de Caldas (Manizales, Colombia). Me postulo al magíster en Física Médica de la PUC Chile y tengo una entrevista con el comité.

Tarea: ayúdame a prepararla.
1. Hazme las 8 preguntas más probables de la entrevista, entre motivación, experiencia práctica, conocimientos técnicos y planes a futuro.
2. Para cada pregunta, dame una guía breve de qué debería incluir mi respuesta, apoyándote en mi experiencia hospitalaria. No inventes logros ni datos que yo no te haya dado.

Formato: una lista numerada. Cada ítem con "Pregunta:" y "Qué incluir:" (máximo 2 líneas). Ejemplo:
1. Pregunta: ¿Por qué quieres estudiar Física Médica en Chile?
   Qué incluir: tu experiencia en el hospital, qué te falta aprender y por qué este programa.

Tono: profesional y directo, en español - Colombia. 

**Respuesta:** 
1. Pregunta: ¿Por qué decides dar el paso de la Ingeniería Física a un Magíster en Física Médica específicamente en nuestra universidad?
Qué incluir: cómo tu formación base te dio rigor técnico y cómo tu práctica en el SES Hospital Universitario de Caldas despertó tu interés clínico, conectando esto con la proyección de la PUC Chile.
2. Pregunta: Cuéntanos en detalle qué funciones o actividades desempeñaste durante tu práctica hospitalaria en Manizales.
Qué incluir: las áreas clínicas en las que rotaste o apoyaste dentro del hospital (radioterapia, diagnóstico por imagen o medicina nuclear) y tu rol diario con el equipo médico.
3. Pregunta: ¿Cuál fue el reto técnico o operativo más complejo que enfrentaste en el entorno clínico del SES y cómo lo abordaste?
Qué incluir: una situación real de tu práctica (adaptación a protocolos hospitalarios, uso de instrumentación o trabajo interdisciplinario) y el criterio técnico que aplicaste para resolverla.
4. Pregunta: En el entorno hospitalario, el margen de error es mínimo. ¿Qué aprendiste sobre control de calidad y protección radiológica en tu experiencia previa?
Qué incluir: la importancia de la verificación dosimétrica, la seguridad del paciente y el cumplimiento normativo que observaste o aplicaste durante tu pasantía en Caldas.
5. Pregunta: Desde el punto de vista físico, ¿cuál es la diferencia fundamental entre la interacción de fotones y electrones con el tejido biológico en radioterapia?
Qué incluir: los mecanismos de atenuación exponencial y deposición de dosis en profundidad (curva de porcentaje de dosis en profundidad y efecto *build-up* para fotones frente al alcance finito de electrones).
6. Pregunta: Un médico radioncólogo o radiólogo te pide ajustar un parámetro técnico que compromete la calidad de imagen o la dosis al paciente. ¿Cómo manejas esa comunicación?
Qué incluir: tu capacidad de traducir conceptos físicos complejos a un lenguaje clínico claro, priorizando siempre la seguridad radiológica y el trabajo colaborativo basado en evidencia.
7. Pregunta: El magíster tiene un componente fuerte de investigación además de la formación clínica. ¿Qué temas o líneas te interesaría explorar en tu tesis?
Qué incluir: inquietudes técnicas que te hayan surgido durante tu paso por el hospital universitario en Colombia y cómo te gustaría profundizarlas con las herramientas de la PUC.
8. Pregunta: Una vez termines el posgrado, ¿cuál es tu proyección profesional y cómo planeas aplicar esta formación?
Qué incluir: tu interés en consolidarte como física médica clínica o investigadora, mencionando si buscas aportar al desarrollo de la especialidad en Colombia, en Chile o en la región.

**Qué cambió:****Qué cambió:** Agregué el rol, el contexto de mi práctica en el hospital, el formato con ejemplo y la restricción de no inventar datos. La primera respuesta era un poco más generica teniendo en cuenta que no conoce mi contexto, mi experien    etc, la segunda respuestasabe    mi contexto y que busco para esta preparación. 

## Prompt 3: Explicación de concepto

**Antes:** Explícame qué es un acelerador lineal.

**Respuesta:** Un **acelerador lineal** (o **LINAC**) es una máquina que impulsa partículas subatómicas con carga eléctrica —como electrones o protones— en línea recta hasta alcanzar velocidades cercanas a la de la luz. Para lograrlo, utiliza campos electromagnéticos de alta frecuencia dentro de un tubo al vacío.

Su funcionamiento se basa en un principio de atracción y repulsión sincronizada. Un cañón inicial libera las partículas dentro de un tubo largo que contiene una fila de cilindros metálicos huecos. A estos cilindros se les aplica una corriente alterna que cambia su carga eléctrica (de positiva a negativa y viceversa) miles de millones de veces por segundo. Cada vez que una partícula sale de un cilindro, el siguiente adopta la carga opuesta para atraerla hacia adelante mientras el anterior la empuja. Como las partículas viajan cada vez más rápido tras cada impulso, los cilindros se fabrican progresivamente más largos para que la partícula pase por ellos en el instante exacto en que cambia la polaridad.

Al llegar al final del recorrido, el haz de partículas de alta energía se aprovecha en distintos campos. Su aplicación más extendida está en la **medicina oncológica**, donde los electrones acelerados chocan contra una placa de tungsteno para generar rayos X de alta precisión capaces de destruir tumores sin dañar los órganos sanos vecinos. En la **investigación científica**, funcionan como la etapa inicial de arranque para grandes aceleradores circulares o como laboratorios independientes para estudiar las partículas fundamentales de la materia. Además, en la **industria** se utilizan para esterilizar equipos médicos, inspeccionar soldaduras en piezas metálicas gruesas y modificar las propiedades de ciertos plásticos mediante radiación.

**Después:** Actúa como un físico médico con experiencia en radioterapia que explica a estudiantes.

Contexto: soy ingeniera física y me estoy preparando para un magíster en Física Médica, pero quiero profundizar más en  cómo funciona un acelerador lineal clínico (LINAC) en radioterapia.

Tarea: explícame qué es y cómo funciona.

Formato:
- Una definición de máximo 2 frases.
- Sus 4 componentes principales, cada uno con una línea sobre qué hace.
- Una analogía cotidiana que me ayude a visualizar cómo se aceleran los electrones.
- Una pregunta de repaso al final para comprobar que entendí.

Restricciones: máximo 250 palabras, sin fórmulas complicadas, en español - Colombia. 

**Respuesta:** Un acelerador lineal clínico (LINAC) es un equipo médico que acelera electrones a velocidades cercanas a la de la luz mediante ondas electromagnéticas de alta frecuencia. Su propósito es entregar haces de radiación ionizante de alta energía (electrones o rayos X) con precisión milimétrica para destruir tumores, protegiendo al máximo los tejidos sanos circundantes.

**Componentes principales:**

* **Cañón de electrones:** Libera electrones desde un filamento caliente por emisión termoiónica y los inyecta hacia el sistema acelerador.
* **Generador de microondas (Magnetrón o Klystron):** Produce pulsos de radiofrecuencia de alta potencia que proporcionan la energía electromagnética para impulsar las partículas.
* **Guía de ondas aceleradora:** Tubo al vacío con cavidades resonantes donde los electrones ganan energía cinética al interactuar con las microondas.
* **Cabezal de tratamiento:** Contiene el blanco de tungsteno para generar rayos X por radiación de frenado, además de filtros y colimadores multilámina que moldean el haz hacia el tumor.

**Analogía cotidiana:**
Imagina a un surfista (el electrón) remando para alcanzar una ola gigante (la onda de microondas). Si entra en el momento exacto, la ola lo empuja continuamente hacia adelante, transfiriéndole energía para que alcance su máxima velocidad sin que el surfista tenga que nadar más fuerte.

**Pregunta de repaso:**
Si quisieras tratar un tumor cutáneo superficial en lugar de uno profundo en el pulmón, ¿qué elemento del cabezal deberías retirar de la trayectoria del haz y por qué?

**Qué cambió:** **Qué cambió:** Agregué el rol, el contexto de mi formación, un formato con definición, componentes, analogía y pregunta de repaso, y un límite de 250 palabras. La primera respuesta es de nuevo muy general y pueden quedar muchas repuestas en el aire la segunda es mucho más clara, explicativa y más corta.

## Prompt 4:plan de preparación para parcial

**Antes:** Dame un plan para estudiar física de radiaciones.

**Respuesta:** El estudio de la física de radiaciones se divide en tres etapas progresivas de doce semanas: comprender qué es la radiación y cómo se origina, analizar qué ocurre cuando atraviesa la materia y aprender cómo medirla y protegerse de ella.

### Fase 1: El origen de la radiación (Semanas 1 a 3)

* **Semana 1: El núcleo atómico.** Estudia cómo se organizan los protones y neutrones, qué mantiene unido al núcleo y por qué algunos átomos son estables mientras que otros tienen exceso de energía o masa y buscan liberarla.
* **Semana 2: Tipos de desintegración radiactiva.** Analiza las formas en que un núcleo inestable se transforma: emisión de partículas alfa (núcleos de helio pesados), partículas beta (electrones o positrones rápidos) y rayos gamma (fotones de alta energía sin masa).
* **Semana 3: Ritmo de desintegración.** Comprende el concepto de vida media (el tiempo que tarda en desintegrarse la mitad de una muestra), la actividad radiactiva y cómo se comportan las cadenas donde un elemento radiactivo se convierte en otro que también es radiactivo.

### Fase 2: Interacción con la materia (Semanas 4 a 7)

* **Semana 4: Partículas pesadas cargadas.** Observa cómo los protones o partículas alfa frenan bruscamente al chocar con los electrones de un material, depositando casi toda su energía justo antes de detenerse por completo (fenómeno clave en terapias contra el cáncer).
* **Semana 5: Electrones y positrones.** Estudia su trayectoria errática al atravesar un material y cómo, al frenarse cerca de núcleos pesados, emiten radiación de frenado (el mecanismo principal para generar rayos X en equipos médicos).
* **Semana 6: Fotones (Rayos X y gamma).** Analiza los tres mecanismos principales mediante los cuales la luz de alta energía interactúa con los átomos: el efecto fotoeléctrico (absorción total), la dispersión Compton (rebote con pérdida de energía) y la producción de pares (conversión de energía en materia).
* **Semana 7: Neutrones.** Comprende por qué, al no tener carga eléctrica, los neutrones penetran profundamente en la materia y solo se detienen chocando directamente contra otros núcleos, especialmente aquellos ricos en hidrógeno como el agua o el plástico.

### Fase 3: Medición, efectos biológicos y seguridad (Semanas 8 a 12)

* **Semana 8: Magnitudes de dosis.** Diferencia entre la cantidad de radiación que hay en el ambiente, la energía que realmente absorbe un material y el daño biológico estimado según el tipo de radiación y el órgano afectado.
* **Semana 9: Principios de dosimetría.** Aprende cómo se infiere la energía depositada en un tejido humano midiendo la carga eléctrica generada dentro de una pequeña cavidad de gas.
* **Semana 10: Detectores de radiación.** Conoce el funcionamiento de los instrumentos de medición: detectores basados en gas (como el contador Geiger), cristales que emiten destellos de luz al recibir radiación (centelleadores) y sensores semiconductores.
* **Semana 11: Radiobiología básica.** Estudia cómo la radiación rompe las cadenas de ADN de forma directa o generando radicales libres en el agua celular, y por qué distintos tipos de radiación causan niveles diferentes de daño biológico.
* **Semana 12: Protección radiológica.** Domina los tres pilares fundamentales de seguridad (minimizar el tiempo de exposición, maximizar la distancia a la fuente y interponer blindajes adecuados como plomo u hormigón), junto con las normativas internacionales vigentes.

### Recomendaciones de estudio y libros clave

* **Método de estudio:** Dedica la mitad de tu tiempo a comprender los mecanismos físicos de forma visual y conceptual (imaginando las colisiones y trayectorias), y la otra mitad a analizar casos prácticos de aplicación médica o industrial.
* **Textos recomendados:** *Atoms, Radiation, and Radiation Protection* de James E. Turner ofrece explicaciones conceptuales muy claras antes de entrar en detalles técnicos, mientras que *Radiation Detection and Measurement* de Glenn F. Knoll es la guía de referencia para entender cómo funcionan los instrumentos de laboratorio.

**Después:** Actúa como un tutor de física médica que prepara estudiantes de posgrado.

Contexto: soy ingeniera física y quiero repasar física de radiaciones en 2 semanas, con 1 hora de estudio al día. Ya manejo el tema pero lo he olvidado un poco. 

Tarea: arma un plan de estudio día por día.

Formato: texto corrido, en párrafos, sin tablas, sin viñetas y sin listas. Un párrafo para la primera semana y otro para la segunda, mencionando en orden qué tema y qué actividad hago cada día (por ejemplo, resolver ejercicios o resumir un capítulo). Cierra con un párrafo corto que recomiende qué tipo de recursos usar, sin inventar títulos ni autores.

Restricciones: máximo 300 palabras, lenguaje claro, en español - Colombia. 

**Respuesta:**  Durante la primera semana consolidarás los fundamentos físicos y la interacción con la materia. El lunes repasarás la estructura atómica, los niveles de energía y las transiciones electrónicas, elaborando un mapa conceptual rápido. El martes estudiarás la desintegración radiactiva, las leyes exponenciales y las constantes de decaimiento, resolviendo cinco problemas numéricos de actividad y vida media. El miércoles abordarás la producción de rayos X, comparando la radiación de frenado y la característica mediante un cuadro comparativo escrito a mano. El jueves analizarás la interacción de fotones con la materia (efecto fotoeléctrico, dispersión Compton y producción de pares), esquematizando las secciones eficaces según el número atómico y la energía. El viernes revisarás los coeficientes de atenuación lineal y másico, calculando capas hemirreductoras en distintos materiales. El sábado estudiarás la interacción de partículas cargadas pesadas y electrones, resumiendo las diferencias entre poder de frenado colisional y radiativo. El domingo realizarás un autodiagnóstico integrador de veinte preguntas teóricas para afianzar conceptos.

En la segunda semana te enfocarás en la dosimetría y los principios de protección radiológica. El lunes diferenciarás exposición, kerma y dosis absorbida, redactando las relaciones matemáticas entre estas magnitudes en condiciones de equilibrio electrónico. El martes repasarás la teoría de cavidades de Bragg-Gray y Spencer-Attix, desarrollando las ecuaciones principales paso a paso. El miércoles analizarás el funcionamiento de los detectores básicos (cámaras de ionización, dosímetros termoluminiscentes y semiconductores), listando sus ventajas y limitaciones clínicas. El jueves estudiarás las magnitudes de protección radiológica, diferenciando dosis equivalente y efectiva mediante ejercicios de ponderación por tejido y radiación. El viernes revisarás los principios de blindaje para haces primarios y secundarios, calculando espesores de barrera. El sábado analizarás la radiobiología básica, enfocándote en las curvas de supervivencia celular y el modelo lineal-cuadrático. El domingo resolverás un simulacro cronometrado tipo examen de posgrado para evaluar tu agilidad.

Para aprovechar cada sesión, apóyate en textos clásicos de referencia en física radiológica, guías técnicas de organismos internacionales de energía atómica y protocolos internacionales de dosimetría clínica, complementando con bancos de preguntas de exámenes de certificación y hojas de cálculo propias para verificar tus desarrollos matemáticos.

**Qué cambió:** Agregué el rol, mi nivel y tiempo disponible, el formato (texto corrido en párrafos) y un límite de 300 palabras. La primera respuesta fue buena sin embargo buscaba algo más claro y rapido de leer, por eso lo pedi sin tantas especificaciones. 

## Prompt 5: Menú semanal con poco presupuesto 

**Antes:** Dame un menú semanal económico.

**Respuesta:** Este menú semanal económico reutiliza ingredientes clave (arroz, granos, papa, pollo, huevo y vegetales de temporada) para reducir costos y evitar desperdicios.

### Lunes

* **Desayuno:** Avena cocida en agua o leche con banano en rodajas.
* **Almuerzo:** Lentejas guisadas con arroz blanco, tajadas de plátano maduro y ensalada de tomate y cebolla.
* **Cena:** Arepa con huevo revuelto y café o chocolate.

### Martes

* **Desayuno:** Calentado de lentejas del lunes con un huevo frito.
* **Almuerzo:** Pollo sudado (muslo o contramuslo) con papa cocida, yuca y ensalada de repollo y zanahoria.
* **Cena:** Sopa de verduras con fideos y trozos de papa.

### Miércoles

* **Desayuno:** Huevos pericos (con tomate y cebolla) y pan o arepa.
* **Almuerzo:** Arroz con pollo desmechado (sobrante del martes) y verduras picadas.
* **Cena:** Tortilla de papa y cebolla acompañada de aguacate.

### Jueves

* **Desayuno:** Batido de banano con avena y una tostada con queso campesino.
* **Almuerzo:** Frijoles rojos con arroz, huevo frito y ensalada fresca.
* **Cena:** Sándwich de queso y tomate asado en sartén.

### Viernes

* **Desayuno:** Arepa con queso rallado y bebida caliente.
* **Almuerzo:** Pasta corta con salsa de tomate casera y atún enlatado.
* **Cena:** Calentado de frijoles con arroz y tajadas de maduro.

### Sábado

* **Desayuno:** Pancakes de avena y banano (avena licuada, huevo y banano).
* **Almuerzo:** Garbanzos guisados con papa en cubos, arroz y ensalada de pepino.
* **Cena:** Crema de zanahoria y ahuyama con pan tostado.

### Domingo

* **Desayuno:** Huevos al gusto con arepa y chocolate.
* **Almuerzo:** Arroz atollado o guisado con verduras, salchicha o trozos de cerdo económico y patacones.
* **Cena:** Sopa de arroz con menudencias de pollo y cilantro.

### Claves para mantener el presupuesto bajo

* **Proteínas inteligentes:** El huevo, las legumbres (lentejas, frijoles, garbanzos) y los cortes de pollo con hueso (contramuslos, alas o menudencias) aportan la misma proteína por una fracción del costo de la pechuga o la carne de res.
* **Compra a granel:** Adquiere arroz, granos y avena por libra o kilo en plazas de mercado en lugar de paquetes pequeños de supermercado.
* **Cocina por lotes:** Cocina una olla grande de granos al inicio de la semana; sirven tanto para el almuerzo como para calentados en el desayuno o la cena.

**Después:** Actúa como una nutricionista práctica que ayuda a estudiantes universitarios a organizarse con las comidas.

Contexto: soy estudiante, vivo con mi mamá pero me gusta preparar mis propias comidas ya que estoy buscando subir masa muscular, tengo poco tiempo para cocinar entre semana (máximo 30 minutos por comida) y un presupuesto limitado. Tengo estufa, nevera, pero no horno, ni microondas. Puedo cocinar más el domingo para dejar comida lista.

Tarea: arma un menú semanal de lunes a domingo con desayuno, almuerzo y cena.

Formato: texto corrido, sin tablas ni listas. Un párrafo por cada día, mencionando qué como en cada comida. Cierra con un párrafo corto que diga qué preparar el domingo para ahorrar tiempo y qué ingredientes comprar en total.

Restricciones: máximo 400 palabras, ingredientes fáciles de conseguir en Colombia, lenguaje sencillo, en español - Colombia. 

**Respuesta:** **Lunes:** Arrancas el día con un revuelto de tres huevos con tomate y cebolla acompañado de una arepa de maíz con queso campesino y un pocillo de café con leche. Para el almuerzo calientas en la sartén una porción de pechuga de pollo desmechada con arroz blanco, lentejas guisadas y tajadas de aguacate. En la cena preparas un sándwich doble de atún en agua mezclado con un poco de yogur griego o suero costeño, lechuga y tomate, más un banano.

**Martes:** Desayunas avena cocida en leche con un banano picado, una cucharada de mantequilla de maní y dos huevos cocidos aparte para asegurar buena proteína. Al mediodía repites pechuga desmechada con arroz, pero esta vez la acompañas con fríjoles cargamanto y una ensalada fresca de repollo con zanahoria rallada. Para cenar haces unas tortillas de maíz rellenas con carne molida magra, pico de gallo y queso doble crema derretido en la sartén.

**Miércoles:** En la mañana preparas unos pancakes fáciles licuando banano, avena en hojuelas y dos huevos, acompañados de un vaso de leche. Al almuerzo te comes la carne molida que dejaste lista con pasta corta y una buena porción de brócoli salteado con ajo. En la noche cenas una arepa rellena con tres huevos pericos y trocitos de pechuga o queso fresco.

**Jueves:** Comienzas con un calentado rápido de los fríjoles y el arroz que tienes en la nevera, coronado con dos huevos fritos en poco aceite y aguacate. Al mediodía sirves filete de pechuga a la plancha con papa criolla dorada en la sartén y ensalada de pepino con tomate. Para la cena preparas una tortilla española rápida con papa sabanera en láminas finas, cebolla y cuatro huevos.

**Viernes:** Desayunas pan integral tostado en sartén con aguacate espichado y tres huevos revueltos con jamón de pollo. En el almuerzo consumes pasta con atún salteado con cebolla, pimentón y maíz tierno. Por la noche cenas unos patacones pisados en sartén con carne molida, queso rallado y hogao.

**Sábado:** En la mañana disfrutas un batido de leche, avena, banano y mantequilla de maní junto a una arepa con queso. Al mediodía cocinas arroz con pollo usando pechuga en cubos, arveja y zanahoria. En la cena armas unos tacos rápidos con tortillas, fríjoles refritos, huevos revueltos y aguacate.

**Domingo:** Desayunas caldo de costilla o de huevo con papa, cilantro y una arepa. Almuerzas carne de res sudada con yuca cocida, arroz y ensalada de aguacate. Cenas un sándwich caliente de queso campesino, jamón y huevo a la plancha.

**Preparación del domingo y mercado:** El domingo dedica dos horas a cocinar en ollas grandes una tanda de arroz blanco, fríjoles, lentejas, pechuga desmechada y carne molida guisada; guarda todo en recipientes herméticos en la nevera para solo calentar en sartén entre semana. Para tu mercado en tienda de barrio o plaza compra: una cubeta de huevos, pechuga de pollo, carne molida, latas de atún, leche, queso campesino, yogur natural, avena en hojuelas, arroz, pasta, fríjoles, lentejas, arepas, tortillas, pan, bananos, aguacates, papas, yuca, tomates, cebollas, zanahoria, repollo, brócoli y mantequilla de maní.

**Qué cambió:** Agregué el rol, el contexto (poco tiempo, presupuesto limitado y sin algunos utensilios), el formato (un párrafo por día) y un límite de 400 palabras. La primera respuesta fue un menú que puede servir pero no está enfocado en mis necesidades particulares cómo la segunda respuesta qué si lo está. 