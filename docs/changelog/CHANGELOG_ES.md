# Registro de cambios

## 0.10.1

* **Quitar el ruido de fondo de una toma grabada:** una toma guardada tiene un selector **Original | Sin ruido** junto a
  **Escuchar toma**. **Sin ruido** usa una copia sin el ruido de fondo para el entrenamiento, el clip de referencia y
  Hablar; **Original** recupera la grabación sin cambios. El ruido se quita mientras grabas (DPDFNet2 de Ceva, basado en
  DeepFilterNet, un modelo de 10 MB que funciona en el procesador), así que la copia está lista en cuanto paras, incluso
  en un ordenador sin tarjeta gráfica. Si cambias mientras suena la toma, sigue en el mismo punto, así que es fácil
  comparar las dos. El componente opcional **Mejor eliminación de ruido** de Ajustes > Módulos da copias más limpias
  (Inworld Voice Isolator), que se crean la primera vez que pulsas **Sin ruido**. Esta versión necesita una
  actualización de la instalación.
  En macOS 13 solo funciona **Mejor eliminación de ruido**, porque DPDFNet2 necesita macOS 14.
* **La voz generada se marca como creada por IA:** toda la voz que generan Hablar, Libro, Editar y Diseñar (también a
  través de la API y MCP) lleva una marca de agua inaudible (Perth de Resemble AI), y sus archivos, una etiqueta
  «AI-generated with Mimvox» que se conserva en las exportaciones y los vídeos.
* **El entrenamiento ya no se detiene por falta de memoria cuando sobra:** en Linux, una pausa breve, como cuando un
  entrenamiento guarda su progreso, contaba como falta de memoria aunque la mayor parte de la RAM estuviera libre. Ahora
  Mimvox detiene un modelo solo cuando el ordenador además tiene que volver a leer memoria del disco.
* **OmniVoice puede usar una voz nueva en tarjetas como la GTX 1650:** allí fallaba la comprobación de un clip de
  referencia nuevo, porque los pesos de media precisión de Whisper dan resultados no válidos en esas tarjetas. Ahora
  Whisper se vuelve a ejecutar con precisión completa y la mantiene durante el resto de la sesión.
* **MCP enumera los modelos:** la nueva herramienta `list_models` da cada modelo de clonación de voz instalado con sus
  idiomas y las marcas de voz que usa. Las herramientas de libros y de Relocutar indican que las marcas también
  funcionan ahí, y ahora las herramientas llaman a Redub como la aplicación: Edit (Editar).
* **Cambiar el idioma de la aplicación cambia todos los textos a la vez:** las tarjetas de grabación se vuelven a cargar
  en el nuevo idioma, las líneas de error antiguas desaparecen y los pasos de la instalación muestran sus nombres en el
  nuevo idioma.
* **Auto vuelve a estar en la lista de modelos de Hablar para el ucraniano:** con HolosTTS instalado, la lista mostraba
  HolosTTS pero no Auto.
* **Los textos se apartan de los bordes:** una parte de grabación con un título de dos líneas tiene espacio arriba y
  abajo, y el botón de exportar de la tarjeta Resultados de Hablar se queda dentro de la tarjeta en todos los idiomas.

## 0.10.0

* **La aplicación en 15 idiomas:** un botón con una bandera en la barra superior elige el idioma: inglés, ucraniano,
  ruso, alemán, francés, español, italiano, japonés, chino simplificado, portugués de Brasil, coreano, hindi, turco,
  polaco e indonesio. Al primer inicio se elige el idioma del sistema. Todas las pantallas lo siguen: la instalación,
  Voz, Hablar, Libro, Editar, Diseñar, Ajustes, el reproductor, las actualizaciones, los diálogos de archivos, los
  mensajes de error y los propios mensajes del motor de voz (errores, pasos de la instalación, notas de grabación,
  niveles de lectura y preajustes). Las descripciones de Diseñar para VoxCPM2 siguen en inglés, porque las lee el
  modelo. Los clientes de la API y de MCP siguen en inglés salvo que pidan otro idioma con `engine.language`.
* **Notas de la versión en tu idioma:** la ventana Actualizaciones y el aviso de actualización muestran las notas de
  cada versión en el idioma de la aplicación.
* **Entrada del menú y aviso del micrófono traducidos:** la entrada de la aplicación en el menú de Linux y la pregunta
  de macOS para acceder al micrófono siguen el idioma del sistema en los mismos 15 idiomas.
* **El README en 15 idiomas,** cada uno con sus propios botones de descarga; una barra de idiomas bajo el título permite
  pasar de uno a otro.
* **Todos los textos caben en la ventana más pequeña:** en los 15 idiomas a 1040×620, los títulos de los modos de
  Editar pasan a dos líneas en lugar de invadir la tarjeta siguiente, Libro mantiene a la vista sus botones Leer el
  libro y Pausar (la parte de las voces se desplaza), el menú de idiomas se desplaza en lugar de salirse de la ventana,
  el menú de exportación muestra todos sus controles de fotos y los textos que se cortaban con «…» ahora continúan en
  la línea siguiente. Una prueba comprueba cada pantalla en cada idioma a ese tamaño.
* **Marcas de voz para todos los modelos:** escribe `[laugh]`, `[sigh]`, `[oh]`, `[ah]` o `[hmm]` para un sonido,
  `[whisper]`, `[shout]`, `[sad]`, `[happy]` o `[angry]` para leer el resto de la frase con ese estilo, y `[slow]` o
  `[fast]` para su velocidad. El botón **Marcas** de Hablar las inserta y dice qué grupos no usa el modelo elegido y
  qué modelo sí; se resaltan en el texto, y una línea debajo enumera las marcas que el modelo omite. Las mismas marcas
  funcionan en Libro, Editar, la API y MCP ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Una guía en Hablar:** **Cómo funcionan las marcas**, en la lista de Marcas, explica las marcas, el acento de las
  palabras (`+` antes de la vocal tónica) y los fonemas de OmniVoice, con un ejemplo de cada uno; su flecha vuelve a la
  lista. El número de palabras y la duración del audio pasaron a la línea bajo el cuadro de texto, y **Abrir archivo de
  texto** se convirtió en un icono, así que la fila sobre el texto cabe en todos los idiomas.
* **Hablar detecta texto en otro idioma:** cuando el texto parece estar en un idioma distinto del elegido, una línea
  bajo **Idioma** lo indica, y **Cambiar** elige el idioma del texto.
* **Cuatro pestañas:** Voz (Grabar y Entrenar tras un selector «1 Grabar | 2 Entrenar», con el progreso del
  entrenamiento en la pestaña), Hablar, Editar (antes Redub), Diseñar; las pestañas son tan anchas como sus nombres en
  todos los idiomas.
* **Un vídeo se reproduce en la barra del reproductor:** su imagen es una miniatura junto al título en todas las
  pantallas. Un clic la muestra en grande, donde un clic pausa o reanuda; Esc, un clic fuera de ella u otra pestaña la
  devuelven a su sitio. Un doble clic (o el botón de pantalla completa) muestra solo la imagen en toda la pantalla; Esc
  sale de ella.
* **Volumen en la barra del reproductor:** un control deslizante y un botón para silenciar; el nivel se guarda para el
  próximo inicio.
* **Los mensajes ya no tapan botones:** ahora un mensaje aparece bajo la barra superior; antes tapaba durante unos
  segundos Generar y los demás botones de la parte inferior de una pantalla.
* **Editar sin voz:** el texto que te pide añadir una voz continúa en la línea siguiente en lugar de meterse bajo el
  botón principal.
* **El modo Libro sigue siendo rápido con libros largos:** solo se construyen los capítulos cercanos a la parte visible
  de la lista, y ya no se vuelve a calcular el hash de los capítulos de un libro leído en cada redibujado. Con un libro
  de 46 capítulos, redibujar Hablar tarda 0,85 ms en lugar de 1,3 a 2,1 ms, y mover el puntero sobre él, 0,35 ms por
  fotograma en lugar de 0,5. Las compilaciones de desarrollo compilan sus dependencias optimizadas, lo que las hace
  unas tres veces más rápidas.
* **Un Mac ocupado ejecuta los modelos en lugar de detenerlos:** con muchos programas abiertos, macOS pasa su memoria
  inactiva a swap mientras se carga un modelo, y Mimvox detenía OmniVoice por ello con el 30% de la RAM disponible, así
  que nada podía hablar. Ahora un modelo solo se detiene cuando el Mac vuelve a leer memoria del swap, que es cuando se
  ralentiza. En un Mac de 24 GB con Chrome, Telegram y Cursor abiertos, OmniVoice vuelve a hablar; junto a un programa
  que mantiene ocupados 13 GB, sigue deteniéndose en menos de un segundo.
