"""Spanish (es) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        'No hay materiales válidos en los objetos seleccionados',
    'Info':
        'Información',
    'Normal':
        'Normal',
    'Roughness':
        'Rugosidad',
    'Metallic':
        'Metálico',
    'Ambient Occlusion':
        'Oclusión ambiental',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'Copia el nodo de textura de imagen activo y lo establece como ajuste predefinido para capturar.',
    'Copy':
        'Copiar',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        'Pega el nodo de destino de captura en todos los materiales de los objetos seleccionados, usando los ajustes de nodo copiados antes con el botón «Copiar»',
    'Paste':
        'Pegar',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        'Borra el nodo de destino de captura, si existe, en todos los materiales de los objetos seleccionados',
    'Delete':
        'Borrar',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        'Asigna un nodo Mapa UV a cada textura de imagen que cumpla el filtro introducido, en todos los materiales de los objetos seleccionados',
    'Assign UV Map Node':
        'Asignar nodo Mapa UV',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        'Con el nombre de mapa UV indicado arriba, sobrescribe el nombre del mapa UV del contenedor UV elegido, en todos los objetos seleccionados. Si el contenedor UV no existe, se crea un nuevo mapa UV con ese nombre',
    'Overwrite UV Slot Name':
        'Sobrescribir nombre del contenedor UV',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        'Establece el contenedor UV elegido arriba como contenedor «activo» en todos los objetos seleccionados. No modifica el nombre del mapa UV',
    'Set UV Slot as Active':
        'Establecer contenedor UV como activo',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        'Asigna el nombre de color de vértices indicado arriba a todos los nodos de atributo de color, en todos los materiales de los objetos seleccionados',
    'Assign Name to Color Nodes':
        'Asignar nombre a nodos de color',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        'Renombra el contenedor de colores de vértices elegido en todos los objetos seleccionados, con el nombre indicado arriba. Los objetos que no tienen ese contenedor se omiten',
    'Rename Vertex Color Slot':
        'Renombrar contenedor de colores de vértices',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        'Garantiza que cada objeto seleccionado tenga al menos tantos contenedores de colores de vértices como el número elegido arriba, creando capas de relleno donde haga falta. Las capas nuevas usan el dominio y el tipo de dato elegidos abajo',
    'Create Vertex Color Layer(s)':
        'Crear capa(s) de colores de vértices',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        'Convierte el contenedor de atributo de color elegido, en todos los objetos seleccionados, al dominio y tipo de dato elegidos arriba. Se omiten los contenedores que ya coinciden y los objetos que no tienen el contenedor elegido',
    'Convert Vertex Color Slot':
        'Convertir contenedor de colores de vértices',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        'Aplica el modo de fundido elegido arriba a todos los materiales de los objetos seleccionados, ajustando su método de procesamiento y sus nodos alfa',
    'Set Blend Mode':
        'Establecer modo de fundido',
    'Stores the currently active, selected node as a template':
        'Guarda el nodo activo seleccionado como plantilla',
    'Set as Template Node':
        'Establecer como nodo plantilla',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        'Busca todos los nodos del mismo tipo en todos los materiales de los objetos seleccionados y copia en ellos los ajustes del nodo plantilla. El nodo plantilla original no se modifica y debe seguir existiendo',
    'Unify Node Settings':
        'Unificar ajustes de nodos',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        'Busca todos los nodos BSDF Principista o sombreador de emisión en todos los materiales de los objetos seleccionados y los cambia al sombreador elegido arriba',
    'Switch Shader':
        'Cambiar sombreador',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        'Aplica la plantilla de material elegida a todos los materiales de los objetos seleccionados, intentando conservar la textura de imagen de albedo si existe',
    'Apply Material Template':
        'Aplicar plantilla de material',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'Establece el material activo como plantilla personalizada. Su configuración de nodos se puede aplicar luego a otros materiales con la opción «Plantilla personalizada»',
    'Set Active Material as Template':
        'Establecer material activo como plantilla',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        'Busca la textura difusa de la cara activa y la selecciona en el editor de imágenes',
    'Find Active Face Texture':
        'Buscar textura de la cara activa',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        'Copia la textura difusa de la cara activa y la guarda para pegarla en el material de otra cara',
    'Copy Active Face Texture':
        'Copiar textura de la cara activa',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        'Pega la textura difusa copiada antes en el material activo de la cara activa seleccionada',
    'Paste Active Face Texture':
        'Pegar textura de la cara activa',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        'Busca la textura difusa de cada material de los objetos seleccionados y renombra el material con el nombre de la textura (sin la extensión de archivo). Los materiales que comparten textura difusa pero difieren en otros aspectos se numeran (_2, _3, etc.). Los duplicados exactos se reemplazan por el material que ya tiene ese nombre',
    'Copy Diffuse Texture to Material Name':
        'Copiar textura difusa al nombre del material',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        'Busca en las mallas seleccionadas materiales asignados con una característica concreta y aísla esos polígonos en un objeto separado (y, opcionalmente, en una colección propia)',
    'Isolate by Material Trait':
        'Aislar por característica del material',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        'Actualiza los ajustes de descarte de caras traseras en todos los materiales de los objetos seleccionados, según los ajustes de arriba',
    'Update Backface Culling':
        'Actualizar descarte de caras traseras',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        'Renombra TODAS las texturas de este archivo de Blender generando un hash MD5 único para cada una',
    'Rename All Textures by Hash':
        'Renombrar todas las texturas por hash',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        'Revisa todos los materiales de los objetos seleccionados en busca de problemas comunes: imágenes que faltan, nombres de mapa UV o de atributo de color que no existen en el objeto, falta de salida de material y contenedores de material vacíos. No se modifica nada. El informe completo se escribe en un texto del editor de texto',
    'Audit Materials':
        'Revisar materiales',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        'Busca las texturas de normales, rugosidad, metálico y oclusión ambiental que corresponden a la textura de albedo de cada material (por nombre de archivo, p. ej. brick_n, brick_r, brick_m, brick_ao) y las conecta al BSDF Principista, en todos los materiales de los objetos seleccionados. Las entradas ya conectadas no se modifican',
    'Hook Up Texture Sets':
        'Conectar conjuntos de texturas',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        'Busca materiales de los objetos seleccionados con contenido idéntico (mismos ajustes, nodos, valores, conexiones y píxeles de textura) y los fusiona en uno. Los nombres se ignoran: «Brick» y «Brick.001» solo se fusionan si de verdad son iguales, y también se fusionan materiales idénticos con nombres sin relación. Todos los usuarios de un duplicado en este archivo de Blender pasan al material conservado, y los contenedores de material que acaban con el mismo material se reducen a uno',
    'Merge Duplicate Materials':
        'Fusionar materiales duplicados',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'Nodos',
    'Transparency & Backface Culling':
        'Transparencia y caras traseras',
    'UV & Vertex Colors':
        'UV y colores de vértices',
    'Isolate':
        'Aislar',
    'Enable':
        'Habilitar',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'Habilita o deshabilita el color decorativo opcional del nodo de destino de captura',
    'Color':
        'Color',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'Color del nodo de destino de captura. Es solo estético: hace que el nodo sea más fácil de encontrar',
    'UV Map':
        'Mapa UV',
    'Name of the UV map to set in the UV Map node':
        'Nombre del mapa UV que se establece en el nodo Mapa UV',
    'Filter':
        'Filtro',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'Solo se modificarán los nodos de textura de imagen con este formato de archivo',
    'UV Slot':
        'Contenedor UV',
    'The UV Slot that will be modified by the buttons below':
        'El contenedor UV que modifican los botones de abajo',
    'UV Slot 1':
        'Contenedor UV 1',
    'The first UV slot in the object mesh(es)':
        'El primer contenedor UV de la(s) malla(s) del objeto',
    'UV Slot 2':
        'Contenedor UV 2',
    'The second UV slot in the object mesh(es)':
        'El segundo contenedor UV de la(s) malla(s) del objeto',
    'Name':
        'Nombre',
    'Name to set in the selected Vertex Color slot':
        'Nombre que se asigna al contenedor de colores de vértices elegido',
    'Slot':
        'Contenedor',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        'El contenedor de colores de vértices (capa de atributo de color) que modifican los botones de abajo. El contenedor 1 es la primera capa de la malla',
    'Domain':
        'Dominio',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'El dominio al que el botón «Convertir contenedor de colores de vértices» convierte el contenedor elegido',
    'Vertex':
        'Vértice',
    'One color per vertex':
        'Un color por vértice',
    'Face Corner':
        'Esquina de cara',
    'One color per face corner, allowing hard color splits between faces':
        'Un color por esquina de cara, lo que permite cortes de color nítidos entre caras',
    'Data Type':
        'Tipo de dato',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'El tipo de dato al que el botón «Convertir contenedor de colores de vértices» convierte el contenedor elegido',
    '32-bit floating point color per channel - recommended for baked HDR light':
        'Color decimal de 32 bits por canal: recomendado para iluminación HDR capturada',
    'Byte Color':
        'Color byte',
    '8-bit integer color per channel - the most common format for game engines':
        'Color entero de 8 bits por canal: el formato más común en motores de juegos',
    'Blend Mode':
        'Modo de fundido',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        'El modo de fundido que se establece en los materiales. Alpha Blend usa el método de procesamiento «Fundido». Opaco y Alpha Clip usan «Tramado»',
    'Opaque':
        'Opaco',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        'Sin transparencia. Se elimina cualquier conexión a la entrada «Alfa» del BSDF Principista (el valor vuelve a 1,0) y cualquier montaje Mezclar sombreadores + BSDF Transparente se reduce a una conexión directa del sombreador',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'Los píxeles serán 100 % transparentes o 100 % opacos',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'Los píxeles pueden tener cualquier transparencia entre 0 y 100 %',
    'Only materials that satisfy this filter will be modified':
        'Solo se modificarán los materiales que cumplan este filtro',
    'None':
        'Ninguno',
    'No filter. All materials will be modified':
        'Sin filtro. Se modificarán todos los materiales',
    'Principled BSDF Alpha':
        'Alfa de BSDF Principista',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'El material debe tener un nodo Principista cuya entrada «Alfa» esté conectada a otro nodo o sea menor que 1,000',
    'Transparent BSDF':
        'BSDF Transparente',
    'There must be at least one Transparent BSDF in the material':
        'El material debe tener al menos un BSDF Transparente',
    'Clip Threshold':
        'Umbral recorte',
    'This setting is used only by Alpha Clip':
        'Este ajuste solo lo usa Alpha Clip',
    'Copied Node':
        'Nodo copiado',
    'The name of the node from which settings were copied':
        'El nombre del nodo cuyos ajustes se copiaron',
    'Copied Node Type':
        'Tipo de nodo copiado',
    'The type of the node from which settings were copied':
        'El tipo del nodo cuyos ajustes se copiaron',
    'Copied Node Material':
        'Material del nodo copiado',
    'The name of the material containing the node from which settings were copied':
        'El nombre del material que contiene el nodo cuyos ajustes se copiaron',
    'Label Filter':
        'Filtro de etiqueta',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        'Si se indica, el botón Unificar solo afectará a los nodos con esta etiqueta personalizada. ¡Distingue mayúsculas y minúsculas! Déjalo vacío para modificar TODOS los nodos del mismo tipo que el nodo plantilla',
    'Shader':
        'Sombreador',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        'El sombreador al que se cambia en todos los materiales de los objetos seleccionados. Por ejemplo, si eliges Principista, todos los nodos de emisión se cambiarán a Principista',
    'Emission':
        'Emisión',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'Sombreador de brillo total / sin sombreado: no le afecta la iluminación de la escena',
    'Principled BSDF':
        'BSDF Principista',
    'Standard shader in Blender, affected by scene lighting':
        'Sombreador estándar de Blender, afectado por la iluminación de la escena',
    'Copied Texture Name':
        'Nombre de la textura copiada',
    'The name of the active image texture copied from a selected face':
        'El nombre de la textura de imagen activa copiada de una cara seleccionada',
    'Template':
        'Plantilla',
    'The node graph template to apply to all materials in all selected objects':
        'La plantilla de nodos que se aplica a todos los materiales de los objetos seleccionados',
    'Emissive + Color + Texture':
        'Emisivo + color + textura',
    'Blends vertex color onto texture, if one exists':
        'Funde el color de vértices sobre la textura, si existe',
    'Emissive + Color':
        'Emisivo + color',
    'Ignores image textures completely':
        'Ignora por completo las texturas de imagen',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + color + textura',
    'Transparency via alpha clip, and emission':
        'Transparencia mediante alpha clip, y emisión',
    'Additive + Color + Texture':
        'Aditivo + color + textura',
    'Combines transparency and emission for an additive effect':
        'Combina transparencia y emisión para un efecto aditivo',
    'Additive + Color':
        'Aditivo + color',
    'Principled + Texture':
        'Principista + textura',
    'Principled shading, with texture':
        'Sombreado Principista, con textura',
    'Principled + Color':
        'Principista + color',
    'Principled shading, with vertex color':
        'Sombreado Principista, con color de vértices',
    'HDR Lightmap':
        'Lightmap HDR',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        'Emisivo, pero con un lightmap HDR aplicado para iluminación capturada. El mapa UV de tu HDR debe llamarse «lightmap» y el nombre de archivo de tu HDR debe contener «light_», «.hdr» o «.exr» para detectarse automáticamente',
    'HDR Lightmap with Alpha':
        'Lightmap HDR con alfa',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'Igual que la plantilla Lightmap HDR, pero con transparencia, usando el canal alfa de la textura difusa/albedo',
    'Mirror UV':
        'Simetrizar UV',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'Efecto espejo / ping-pong aplicado a todos los mapas UV, en los ejes X e Y',
    'Unmirror UV':
        'Quitar simetría UV',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'Quita el efecto espejo / ping-pong de todos los mapas UV, en los ejes X e Y',
    'Custom Template':
        'Plantilla personalizada',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        'Copia el árbol de nodos del material elegido abajo en los demás materiales, conservando la textura difusa/albedo propia de cada material',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        'El material cuyo árbol de nodos usa la opción «Plantilla personalizada». El hueco de la textura difusa/albedo se detecta automáticamente, o puedes marcarlo tú dando la etiqueta «Albedo» a un nodo de textura de imagen. Los cambios posteriores en este material se aplican la próxima vez que se aplique la plantilla',
    'Skip Texture':
        'Omitir textura',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'Ninguna textura cuyo nombre de archivo contenga este texto se asignará en las texturas de imagen al aplicar una plantilla de material (opcional: déjalo vacío si no lo necesitas)',
    'Camera':
        'Cámara',
    'Affects whether backface culling is enabled for the active camera':
        'Determina si el descarte de caras traseras está activo para la cámara activa',
    'Shadow':
        'Sombra',
    'Affects whether backface culling is enabled for shadows':
        'Determina si el descarte de caras traseras está activo para las sombras',
    'Light Probe Volume':
        'Sondas de luz Volumen',
    'Affects whether backface culling is enabled for light probe volume capture':
        'Determina si el descarte de caras traseras está activo para la captura de volúmenes de sondas de luz',
    'Isolate to Collection':
        'Aislar en colección',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        'Si está activo, las mallas aisladas se mueven a una colección aparte para encontrarlas con facilidad',
    'Trait':
        'Característica',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        'La característica que se busca en los materiales para aislar sus caras asignadas en un objeto separado',
    'Transparent':
        'Transparente',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'El material usa transparencia alfa, mediante BSDF Transparente o la entrada alfa del BSDF Principista.',
    'Emissive':
        'Emisivo',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'El material usa un sombreador de emisión o la entrada de emisión del BSDF Principista',
    'Animated':
        'Animado',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'El material usa un nodo de secuencia de imágenes, o contiene datos de animación de claves y/o controladores',
    '{names} and {count} more':
        '{names} y {count} más',
    'Created bake target in {count} material(s).':
        'Destino de captura creado en {count} material(es).',
    'Deleted {count} bake target node(s).':
        '{count} nodo(s) de destino de captura borrado(s).',
    'Created and assigned {count} UV Map node(s).':
        '{count} nodo(s) Mapa UV creado(s) y asignado(s).',
    'Renamed the UV map layer for {count} object(s).':
        'Capa de mapa UV renombrada en {count} objeto(s).',
    'Set the active UV slot for {count} object(s).':
        'Contenedor UV activo establecido en {count} objeto(s).',
    'Assigned vertex color layer in {count} material(s).':
        'Capa de colores de vértices asignada en {count} material(es).',
    'Renamed vertex color slot in {count} object(s).':
        'Contenedor de colores de vértices renombrado en {count} objeto(s).',
    'Converted color attribute slot in {count} object(s).':
        'Contenedor de atributo de color convertido en {count} objeto(s).',
    'Updated alpha settings for {count} material(s).':
        'Ajustes alfa actualizados en {count} material(es).',
    'Applied unified node settings in {count} material(s).':
        'Ajustes de nodos unificados aplicados en {count} material(es).',
    'Switched shader in {count} material(s).':
        'Sombreador cambiado en {count} material(es).',
    'Applied template to {count} material(s).':
        'Plantilla aplicada a {count} material(es).',
    'Renamed {count} material(s).':
        '{count} material(es) renombrado(s).',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '{count} material(es) con la característica «{trait}» aislado(s) en {objects} objeto(s) separado(s).',
    'Updated backface culling settings in {count} material(s).':
        'Ajustes de descarte de caras traseras actualizados en {count} material(es).',
    'Audited {count} material(s) on {objects} object(s).':
        '{count} material(es) revisado(s) en {objects} objeto(s).',
    'Material Audit':
        'Revisión de materiales',
    'Hooked up textures in {count} of {total} material(s).':
        'Texturas conectadas en {count} de {total} material(es).',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '{count} material(es) duplicado(s) fusionado(s) en {kept} material(es).',
    'Node Unify':
        'Unificar nodos',
    'Bake Target Node':
        'Nodo de destino de captura',
    'Material Templates':
        'Plantillas de material',
    'Texture Sets':
        'Conjuntos de texturas',
    'Transparency':
        'Transparencia',
    'Backface Culling':
        'Descartar caras traseras',
    'Vertex Colors':
        'Colores de vértices',
    'Has no nodes':
        'No tiene nodos',
    'Has no Material Output node':
        'No tiene nodo de salida de material',
    'Select a mesh object that has a material with nodes first':
        'Primero selecciona un objeto malla que tenga un material con nodos',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        'No hay ningún nodo de textura de imagen activo con una imagen cargada. Haz clic primero en un nodo de textura de imagen para activarlo',
    'Copied "{image}" as the Bake Target.':
        '«{image}» copiada como destino de captura.',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'No hay ningún destino de captura establecido. Usa primero el botón «Copiar» para establecer uno.',
    'The previously copied Bake Target image texture can no longer be found.':
        'Ya no se encuentra la textura de imagen de destino de captura copiada antes.',
    'There is no active node. Click on a node to set one as active':
        'No hay ningún nodo activo. Haz clic en un nodo para activarlo',
    'Set "{node}" as the template node.':
        '«{node}» establecido como nodo plantilla.',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'Aún no has establecido una plantilla. Usa el botón «Establecer como nodo plantilla» para establecer una.',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'El material que contenía el nodo plantilla ya no existe. Usa el botón «Establecer como nodo plantilla» para establecer uno nuevo',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'El nodo plantilla ya no existe. Usa el botón «Establecer como nodo plantilla» para establecer uno nuevo',
    'The active face has no material with nodes assigned to it.':
        'La cara activa no tiene asignado ningún material con nodos.',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'No se encontró ninguna textura. Asegúrate de que el objeto activo tenga al menos 1 material con al menos 1 textura asignada. Luego entra en el modo Edición, selecciona una cara y vuelve a ejecutar la operación',
    'Copied texture "{image}".':
        'Textura «{image}» copiada.',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'Aún no se ha copiado ninguna textura. Usa primero «Copiar textura de la cara activa».',
    'The copied texture "{image}" can no longer be found.':
        'Ya no se encuentra la textura copiada «{image}».',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        'No se encontró ningún nodo de textura de imagen. Asegúrate de que el objeto activo tenga al menos 1 material con al menos 1 nodo de textura de imagen en su árbol de nodos.',
    'No diffuse textures were found in the selected materials':
        'No se encontraron texturas difusas en los materiales seleccionados',
    'No textures found.':
        'No se encontraron texturas.',
    'No duplicates found among {count} material(s).':
        'No se encontraron duplicados entre {count} material(es).',
    'Nothing is connected to the Material Output node':
        'No hay nada conectado al nodo de salida de material',
    'Select at least one mesh object first':
        'Primero selecciona al menos un objeto malla',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '{count} objeto(s) omitido(s): el contenedor {slot} no existe.',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        'Usa «Crear capa(s) de colores de vértices» para añadir antes los contenedores que faltan.',
    'Data type: {type} / Domain: {domain}':
        'Tipo de dato: {type} / Dominio: {domain}',
    '{count} object(s) already matched the chosen combination.':
        '{count} objeto(s) ya coincidía(n) con la combinación elegida.',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'Aún no se ha establecido una plantilla personalizada. Usa el botón «Establecer material activo como plantilla» o elige un material en el campo «Plantilla personalizada»',
    'The custom template material "{material}" has no nodes.':
        'El material de plantilla personalizada «{material}» no tiene nodos.',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        'El único material seleccionado es la propia plantilla personalizada. Selecciona objetos con otros materiales a los que aplicarla',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '«{material}» establecido como plantilla personalizada. Hueco de la textura de albedo: nodo «{node}».',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '«{material}» establecido como plantilla personalizada. No tiene ningún nodo de textura de imagen, así que no se conservará ninguna textura de albedo.',
    'Replaced {count} duplicate material(s).':
        '{count} material(es) duplicado(s) reemplazado(s).',
    'Selected trait has already been fully isolated in the selected object(s).':
        'La característica elegida ya está aislada por completo en los objetos seleccionados.',
    'There are no textures in this Blender file':
        'No hay texturas en este archivo de Blender',
    'Removed {count} duplicate texture(s).':
        '{count} textura(s) duplicada(s) eliminada(s).',
    '{material}  (used by: {objects})':
        '{material}  (usado por: {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'El objeto «{object}» tiene {count} contenedor(es) de material vacío(s)',
    'Object(s) with no materials at all: {objects}':
        'Objeto(s) sin ningún material: {objects}',
    'No problems found.':
        'No se encontraron problemas.',
    'Found {count} problem(s), {materials} material(s) affected.':
        'Se encontraron {count} problema(s); {materials} material(es) afectado(s).',
    'Full report: Text Editor > "{name}"':
        'Informe completo: Editor de texto > «{name}»',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        'Nada nuevo que conectar: las texturas ya están conectadas, no se encontraron texturas coincidentes junto a las texturas de albedo o no hay ningún BSDF Principista.',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '{count} contenedor(es) de material duplicado(s) reducido(s) en {meshes} malla(s).',
    '... and {count} more.':
        '… y {count} más.',
    'Image Texture node "{node}" has no image':
        'El nodo de textura de imagen «{node}» no tiene imagen',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '{count} capa(s) de colores de vértices creada(s) en {objects} objeto(s).',
    'Kept the albedo texture in {count} of them.':
        'Se conservó la textura de albedo en {count} de ellos.',
    'Renamed {count} texture(s).':
        '{count} textura(s) renombrada(s).',
    '... and {count} more line(s).':
        '… y {count} línea(s) más.',
    'Image "{image}" can\'t be found at: {path}':
        'No se encuentra la imagen «{image}» en: {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'El mapa UV «{name}» (nodo «{node}») no existe en: {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'Plantilla personalizada «{material}» aplicada a {count} material(es).',
    'Saved Node:':
        'Nodo guardado:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'El atributo de color «{name}» (nodo «{node}») no existe en: {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'El atributo «{name}» (nodo «{node}») no existe en: {objects}',
}
