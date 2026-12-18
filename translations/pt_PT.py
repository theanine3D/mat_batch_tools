"""European Portuguese (pt_PT) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        'Não há materiais válidos nos objetos selecionados',
    'Info':
        'Informações',
    'Normal':
        'Normais',
    'Roughness':
        'Rugosidade',
    'Metallic':
        'Metálico',
    'Ambient Occlusion':
        'Oclusão ambiente',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'Copia o nó de textura de imagem ativo e define-o como predefinição para bake.',
    'Copy':
        'Copiar',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        'Cola o nó de destino de bake em todos os materiais dos objetos selecionados, utilizando as definições de nó copiadas antes com o botão "Copiar"',
    'Paste':
        'Colar',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        'Apaga o nó de destino de bake, se existir, em todos os materiais dos objetos selecionados',
    'Delete':
        'Apagar',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        'Atribui um nó Mapa UV a cada textura de imagem que corresponda ao filtro introduzido, em todos os materiais dos objetos selecionados',
    'Assign UV Map Node':
        'Atribuir nó Mapa UV',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        'Utilizando o nome de mapa UV indicado acima, sobrescreve o nome do mapa UV no compartimento UV escolhido, em todos os objetos selecionados. Se o compartimento UV não existir, um novo mapa UV com esse nome será criado',
    'Overwrite UV Slot Name':
        'Sobrescrever nome do compartimento UV',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        'Define o compartimento UV escolhido acima como o compartimento "ativo" em todos os objetos selecionados. Não altera o nome do mapa UV',
    'Set UV Slot as Active':
        'Definir compartimento UV como ativo',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        'Atribui o nome de cor de vértices acima a todos os nós de atributo de cor, em todos os materiais dos objetos selecionados',
    'Assign Name to Color Nodes':
        'Atribuir nome aos nós de cor',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        'Renomeia o compartimento de cores de vértices escolhido em todos os objetos selecionados, utilizando o nome indicado acima. Objetos sem esse compartimento são ignorados',
    'Rename Vertex Color Slot':
        'Renomear compartimento de cores de vértices',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        'Garante que cada objeto selecionado tenha pelo menos tantos compartimentos de cores de vértices quanto o número escolhido acima, criando camadas provisórias onde for necessário. As novas camadas usam o domínio e o tipo de dados escolhidos abaixo',
    'Create Vertex Color Layer(s)':
        'Criar camada(s) de cores de vértices',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        'Converte o compartimento de atributo de cor escolhido, em todos os objetos selecionados, para o domínio e o tipo de dados escolhidos acima. Compartimentos que já correspondem são ignorados, assim como objetos sem o compartimento escolhido',
    'Convert Vertex Color Slot':
        'Converter compartimento de cores de vértices',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        'Aplica o modo de mistura escolhido acima a todos os materiais dos objetos selecionados, definindo o método de renderização e os nós de alfa',
    'Set Blend Mode':
        'Definir modo de mistura',
    'Stores the currently active, selected node as a template':
        'Armazena o nó ativo selecionado como modelo',
    'Set as Template Node':
        'Definir como nó modelo',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        'Procura todos os nós do mesmo tipo em todos os materiais dos objetos selecionados e copia as definições do nó modelo para esses nós. O nó modelo original não é alterado e tem de continuar a existir',
    'Unify Node Settings':
        'Unificar definições dos nós',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        'Encontra todos os nós BSDF Pré-fundamentado ou sombreador de emissão, em todos os materiais dos objetos selecionados, e troca-os pelo sombreador escolhido acima',
    'Switch Shader':
        'Trocar sombreador',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        'Aplica o modelo de material escolhido a todos os materiais dos objetos selecionados, tentando manter a textura de imagem de albedo, se houver',
    'Apply Material Template':
        'Aplicar modelo de material',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'Define o material ativo como modelo personalizado. A configuração de nós dele pode então ser aplicada a outros materiais com a opção "Modelo personalizado"',
    'Set Active Material as Template':
        'Definir material ativo como modelo',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        'Encontra a textura difusa da face ativa e seleciona-a no editor de imagens',
    'Find Active Face Texture':
        'Encontrar textura da face ativa',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        'Copia a textura difusa da face ativa e guarda-a para colar no material de outra face',
    'Copy Active Face Texture':
        'Copiar textura da face ativa',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        'Cola a textura difusa copiada antes no material ativo da face ativa selecionada',
    'Paste Active Face Texture':
        'Colar textura da face ativa',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        'Encontra a textura difusa de cada material dos objetos selecionados e renomeia o material com o nome da textura (sem a extensão do ficheiro). Materiais que compartilham a textura difusa mas diferem em outros pontos são numerados (_2, _3 etc.). Os duplicados exatos são substituídos pelo material que já tem o nome',
    'Copy Diffuse Texture to Material Name':
        'Copiar textura difusa para o nome do material',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        'Procura nas malhas selecionadas materiais atribuídos com uma característica específica e isola esses polígonos num objeto separado (e, opcionalmente, numa coleção própria)',
    'Isolate by Material Trait':
        'Isolar por característica do material',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        'Atualiza as definições de omissão do reverso das faces em todos os materiais dos objetos selecionados, com base nas definições acima',
    'Update Backface Culling':
        'Atualizar omissão do reverso das faces',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        'Renomeia TODAS as texturas deste ficheiro do Blender gerando um hash MD5 único para cada textura',
    'Rename All Textures by Hash':
        'Renomear todas as texturas por hash',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        'Verifica todos os materiais dos objetos selecionados à procura de problemas comuns: imagens ausentes, nomes de mapa UV ou de atributo de cor que não existem no objeto, ausência de saída de material e compartimentos de material vazios. Nada é alterado. O relatório completo é gravado num texto no editor de texto',
    'Audit Materials':
        'Verificar materiais',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        'Encontra as texturas de normais, rugosidade, metálico e oclusão ambiente que pertencem à textura de albedo de cada material (pelo nome do ficheiro, p. ex.: brick_n, brick_r, brick_m, brick_ao) e liga-as ao BSDF Pré-fundamentado, em todos os materiais dos objetos selecionados. Entradas já ligadas não são alteradas',
    'Hook Up Texture Sets':
        'Ligar conjuntos de texturas',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        'Encontra materiais nos objetos selecionados com conteúdo idêntico (mesmas definições, nós, valores, ligações e pixels de textura) e funde-os num só. Os nomes são ignorados: "Brick" e "Brick.001" só são fundidos se forem realmente iguais, e materiais idênticos com nomes sem relação também são fundidos. Todos os utilizadores de um duplicado neste ficheiro do Blender passam para o material mantido, e compartimentos de material que acabam com o mesmo material são reduzidos a um só',
    'Merge Duplicate Materials':
        'Fundir materiais duplicados',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'Nós',
    'Transparency & Backface Culling':
        'Transparência e reverso das faces',
    'UV & Vertex Colors':
        'UV e cores de vértices',
    'Isolate':
        'Isolar',
    'Enable':
        'Ativar',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'Ativa ou desativa a cor decorativa opcional do nó de destino de bake',
    'Color':
        'Cor',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'Cor do nó de destino de bake. É apenas estética: só torna o nó mais fácil de encontrar',
    'UV Map':
        'Mapa UV',
    'Name of the UV map to set in the UV Map node':
        'Nome do mapa UV a definir no nó Mapa UV',
    'Filter':
        'Filtrar',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'Somente os nós de textura de imagem com este formato de ficheiro serão alterados',
    'UV Slot':
        'Compartimento UV',
    'The UV Slot that will be modified by the buttons below':
        'O compartimento UV que será alterado pelos botões abaixo',
    'UV Slot 1':
        'Compartimento UV 1',
    'The first UV slot in the object mesh(es)':
        'O primeiro compartimento UV da(s) malha(s) do objeto',
    'UV Slot 2':
        'Compartimento UV 2',
    'The second UV slot in the object mesh(es)':
        'O segundo compartimento UV da(s) malha(s) do objeto',
    'Name':
        'Nome',
    'Name to set in the selected Vertex Color slot':
        'Nome a definir no compartimento de cores de vértices escolhido',
    'Slot':
        'Compartimento',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        'O compartimento de cores de vértices (camada de atributo de cor) que será alterado pelos botões abaixo. O compartimento 1 é a primeira camada da malha',
    'Domain':
        'Domínio',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'O domínio para o qual o botão "Converter compartimento de cores de vértices" converte o compartimento escolhido',
    'Vertex':
        'Vértices',
    'One color per vertex':
        'Uma cor por vértice',
    'Face Corner':
        'Canto da face',
    'One color per face corner, allowing hard color splits between faces':
        'Uma cor por canto de face, permitindo divisões de cor nítidas entre as faces',
    'Data Type':
        'Tipo de dados',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'O tipo de dados para o qual o botão "Converter compartimento de cores de vértices" converte o compartimento escolhido',
    '32-bit floating point color per channel - recommended for baked HDR light':
        'Cor de ponto flutuante de 32 bits por canal: recomendada para iluminação HDR gerada por bake',
    'Byte Color':
        'Cor byte',
    '8-bit integer color per channel - the most common format for game engines':
        'Cor inteira de 8 bits por canal: o formato mais comum em motores de jogos',
    'Blend Mode':
        'Modo de mistura',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        'O modo de mistura a definir nos materiais. Alpha Blend usa o método de renderização "Blended". Opaco e Alpha Clip usam "Dithered"',
    'Opaque':
        'Opaco',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        'Sem transparência. Qualquer ligação na entrada "Alfa" do BSDF Pré-fundamentado é removida (valor volta para 1,0), e qualquer montagem Mistura de sombreadores + BSDF Transparente é reduzida a uma ligação direta do sombreador',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'Os pixels serão 100% transparentes ou 100% opacos',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'Os pixels podem ter qualquer transparência entre 0 e 100%',
    'Only materials that satisfy this filter will be modified':
        'Somente os materiais que cumprirem este filtro serão alterados',
    'None':
        'Nenhum',
    'No filter. All materials will be modified':
        'Sem filtro. Todos os materiais serão alterados',
    'Principled BSDF Alpha':
        'Alfa do BSDF Pré-fundamentado',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'O material tem de ter um nó Pré-fundamentado cuja entrada "Alfa" esteja ligada a outro nó ou seja menor que 1,000',
    'Transparent BSDF':
        'BSDF Transparente',
    'There must be at least one Transparent BSDF in the material':
        'O material tem de ter pelo menos um BSDF Transparente',
    'Clip Threshold':
        'Limite de recorte',
    'This setting is used only by Alpha Clip':
        'Esta configuração é usada apenas pelo Alpha Clip',
    'Copied Node':
        'Nó copiado',
    'The name of the node from which settings were copied':
        'O nome do nó cujas definições foram copiadas',
    'Copied Node Type':
        'Tipo do nó copiado',
    'The type of the node from which settings were copied':
        'O tipo do nó cujas definições foram copiadas',
    'Copied Node Material':
        'Material do nó copiado',
    'The name of the material containing the node from which settings were copied':
        'O nome do material que contém o nó cujas definições foram copiadas',
    'Label Filter':
        'Filtro de rótulo',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        'Se indicado, o botão Unificar só afetará os nós com este rótulo personalizado. Distingue maiúsculas de minúsculas! Deixe em branco para alterar TODOS os nós do mesmo tipo do nó modelo',
    'Shader':
        'Sombreador',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        'O sombreador para o qual trocar em todos os materiais dos objetos selecionados. Por exemplo, se escolher Pré-fundamentado, todos os nós de emissão serão trocados por Pré-fundamentado',
    'Emission':
        'Emissão',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'Sombreador de brilho total / sem sombreamento: não é afetado pela iluminação da cena',
    'Principled BSDF':
        'BSDF Pré-fundamentado',
    'Standard shader in Blender, affected by scene lighting':
        'Sombreador padrão do Blender, afetado pela iluminação da cena',
    'Copied Texture Name':
        'Nome da textura copiada',
    'The name of the active image texture copied from a selected face':
        'O nome da textura de imagem ativa copiada de uma face selecionada',
    'Template':
        'Modelo',
    'The node graph template to apply to all materials in all selected objects':
        'O modelo de nós a aplicar a todos os materiais dos objetos selecionados',
    'Emissive + Color + Texture':
        'Emissivo + cor + textura',
    'Blends vertex color onto texture, if one exists':
        'Mistura a cor de vértices sobre a textura, se houver',
    'Emissive + Color':
        'Emissivo + cor',
    'Ignores image textures completely':
        'Ignora completamente as texturas de imagem',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + cor + textura',
    'Transparency via alpha clip, and emission':
        'Transparência via alpha clip, e emissão',
    'Additive + Color + Texture':
        'Aditivo + cor + textura',
    'Combines transparency and emission for an additive effect':
        'Combina transparência e emissão para um efeito aditivo',
    'Additive + Color':
        'Aditivo + cor',
    'Principled + Texture':
        'Pré-fundamentado + textura',
    'Principled shading, with texture':
        'Sombreamento Pré-fundamentado, com textura',
    'Principled + Color':
        'Pré-fundamentado + cor',
    'Principled shading, with vertex color':
        'Sombreamento Pré-fundamentado, com cor de vértices',
    'HDR Lightmap':
        'Lightmap HDR',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        'Emissivo, mas com um lightmap HDR aplicado para iluminação gerada por bake. O mapa UV do seu HDR tem de se chamar "lightmap", e o nome do ficheiro do HDR tem de conter "light_", ".hdr" ou ".exr" para ser detetado automaticamente',
    'HDR Lightmap with Alpha':
        'Lightmap HDR com alfa',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'Igual ao modelo Lightmap HDR, mas com transparência, utilizando o canal alfa da textura difusa/albedo',
    'Mirror UV':
        'Espelhar UV',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'Efeito de espelho / pingue-pongue aplicado a todos os mapas UV, nos eixos X e Y',
    'Unmirror UV':
        'Remover espelho UV',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'Remove o efeito de espelho / pingue-pongue de todos os mapas UV, nos eixos X e Y',
    'Custom Template':
        'Modelo personalizado',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        'Copia a árvore de nós do material escolhido abaixo para os outros materiais, mantendo a textura difusa/albedo de cada material',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        'O material cuja árvore de nós é usada pela opção "Modelo personalizado". O espaço da textura difusa/albedo é detetado automaticamente, ou pode marcá-lo dando o rótulo "Albedo" a um nó de textura de imagem. Alterações posteriores neste material são aplicadas na próxima vez que o modelo for aplicado',
    'Skip Texture':
        'Ignorar textura',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'Qualquer textura cujo nome de ficheiro contenha este texto NÃO será atribuída às texturas de imagem ao aplicar um modelo de material (opcional: deixe em branco se não for necessário)',
    'Camera':
        'Câmara',
    'Affects whether backface culling is enabled for the active camera':
        'Define se o omissão do reverso das faces está ativo para a câmara ativa',
    'Shadow':
        'Sombras',
    'Affects whether backface culling is enabled for shadows':
        'Define se o omissão do reverso das faces está ativo para as sombras',
    'Light Probe Volume':
        'Volume de sonda de luz',
    'Affects whether backface culling is enabled for light probe volume capture':
        'Define se o omissão do reverso das faces está ativo na captura dos volumes de sonda de luz',
    'Isolate to Collection':
        'Isolar em coleção',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        'Se ativado, as malhas isoladas são movidas para uma coleção separada, para facilitar a procura',
    'Trait':
        'Característica',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        'A característica a procurar nos materiais, para isolar as faces atribuídas a eles num objeto separado',
    'Transparent':
        'Transparente',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'O material usa transparência alfa, via BSDF Transparente ou a entrada alfa do BSDF Pré-fundamentado.',
    'Emissive':
        'Emissivo',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'O material usa um sombreador de emissão ou a entrada de emissão do BSDF Pré-fundamentado',
    'Animated':
        'Animado',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'O material usa um nó de sequência de imagens, ou contém dados de animação de quadros-chave e/ou controladores',
    '{names} and {count} more':
        '{names} e mais {count}',
    'Created bake target in {count} material(s).':
        'Destino de bake criado em {count} material(is).',
    'Deleted {count} bake target node(s).':
        '{count} nó(s) de destino de bake apagado(s).',
    'Created and assigned {count} UV Map node(s).':
        '{count} nó(s) Mapa UV criado(s) e atribuído(s).',
    'Renamed the UV map layer for {count} object(s).':
        'Camada do mapa UV renomeada em {count} objeto(s).',
    'Set the active UV slot for {count} object(s).':
        'Compartimento UV ativo definido em {count} objeto(s).',
    'Assigned vertex color layer in {count} material(s).':
        'Camada de cores de vértices atribuída em {count} material(is).',
    'Renamed vertex color slot in {count} object(s).':
        'Compartimento de cores de vértices renomeado em {count} objeto(s).',
    'Converted color attribute slot in {count} object(s).':
        'Compartimento de atributo de cor convertido em {count} objeto(s).',
    'Updated alpha settings for {count} material(s).':
        'Definições de alfa atualizadas em {count} material(is).',
    'Applied unified node settings in {count} material(s).':
        'Definições de nós unificadas aplicadas em {count} material(is).',
    'Switched shader in {count} material(s).':
        'Sombreador trocado em {count} material(is).',
    'Applied template to {count} material(s).':
        'Modelo aplicado a {count} material(is).',
    'Renamed {count} material(s).':
        '{count} material(is) renomeado(s).',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '{count} material(is) com a característica "{trait}" isolado(s) em {objects} objeto(s) separado(s).',
    'Updated backface culling settings in {count} material(s).':
        'Definições de omissão do reverso das faces atualizadas em {count} material(is).',
    'Audited {count} material(s) on {objects} object(s).':
        '{count} material(is) verificado(s) em {objects} objeto(s).',
    'Material Audit':
        'Verificação de materiais',
    'Hooked up textures in {count} of {total} material(s).':
        'Texturas ligadas em {count} de {total} material(is).',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '{count} material(is) duplicado(s) fundido(s) em {kept} material(is).',
    'Node Unify':
        'Unificar nós',
    'Bake Target Node':
        'Nó de destino de bake',
    'Material Templates':
        'Modelos de material',
    'Texture Sets':
        'Conjuntos de texturas',
    'Transparency':
        'Transparência',
    'Backface Culling':
        'Omissão do reverso das faces',
    'Vertex Colors':
        'Cores de vértices',
    'Has no nodes':
        'Não tem nós',
    'Has no Material Output node':
        'Não tem nó de saída de material',
    'Select a mesh object that has a material with nodes first':
        'Selecione primeiro um objeto de malha que tenha um material com nós',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        'Não há nenhum nó de textura de imagem ativo com uma imagem carregada. Clique primeiro num nó de textura de imagem para ativá-lo',
    'Copied "{image}" as the Bake Target.':
        '"{image}" copiada como destino de bake.',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'Nenhum destino de bake foi definido. Utilize primeiro o botão "Copiar" para definir um.',
    'The previously copied Bake Target image texture can no longer be found.':
        'A textura de imagem de destino de bake copiada antes não foi mais encontrada.',
    'There is no active node. Click on a node to set one as active':
        'Não há nenhum nó ativo. Clique num nó para ativá-lo',
    'Set "{node}" as the template node.':
        '"{node}" definido como nó modelo.',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'Ainda não definiu um modelo. Utilize o botão "Definir como nó modelo" para definir um.',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'O material que contém o nó modelo não existe mais. Utilize o botão "Definir como nó modelo" para definir um novo',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'O nó modelo não existe mais. Utilize o botão "Definir como nó modelo" para definir um novo',
    'The active face has no material with nodes assigned to it.':
        'A face ativa não tem nenhum material com nós atribuído.',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'Nenhuma textura encontrada. Verifique se o objeto ativo tem pelo menos 1 material com pelo menos 1 textura atribuída. Depois entre no modo de edição, selecione uma face e execute a operação novamente',
    'Copied texture "{image}".':
        'Textura "{image}" copiada.',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'Nenhuma textura foi copiada ainda. Utilize primeiro "Copiar textura da face ativa".',
    'The copied texture "{image}" can no longer be found.':
        'A textura copiada "{image}" não foi mais encontrada.',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        'Nenhum nó de textura de imagem encontrado. Verifique se o objeto ativo tem pelo menos 1 material com pelo menos 1 nó de textura de imagem na árvore de nós.',
    'No diffuse textures were found in the selected materials':
        'Nenhuma textura difusa foi encontrada nos materiais selecionados',
    'No textures found.':
        'Nenhuma textura encontrada.',
    'No duplicates found among {count} material(s).':
        'Nenhum duplicado encontrado entre {count} material(is).',
    'Nothing is connected to the Material Output node':
        'Nada está ligado ao nó de saída de material',
    'Select at least one mesh object first':
        'Selecione primeiro pelo menos um objeto de malha',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '{count} objeto(s) ignorado(s): o compartimento {slot} não existe.',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        'Utilize "Criar camada(s) de cores de vértices" para adicionar antes os compartimentos que faltam.',
    'Data type: {type} / Domain: {domain}':
        'Tipo de dados: {type} / Domínio: {domain}',
    '{count} object(s) already matched the chosen combination.':
        '{count} objeto(s) já correspondia(m) à combinação escolhida.',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'Nenhum modelo personalizado foi definido ainda. Utilize o botão "Definir material ativo como modelo" ou escolha um material no campo "Modelo personalizado"',
    'The custom template material "{material}" has no nodes.':
        'O material de modelo personalizado "{material}" não tem nós.',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        'O único material selecionado é o próprio modelo personalizado. Selecione objetos com outros materiais para aplicá-lo',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '"{material}" definido como modelo personalizado. Espaço da textura de albedo: nó "{node}".',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '"{material}" definido como modelo personalizado. Não tem nenhum nó de textura de imagem, então nenhuma textura de albedo será mantida.',
    'Replaced {count} duplicate material(s).':
        '{count} material(is) duplicado(s) substituído(s).',
    'Selected trait has already been fully isolated in the selected object(s).':
        'A característica escolhida já foi totalmente isolada nos objetos selecionados.',
    'There are no textures in this Blender file':
        'Não há texturas neste ficheiro do Blender',
    'Removed {count} duplicate texture(s).':
        '{count} textura(s) duplicada(s) removida(s).',
    '{material}  (used by: {objects})':
        '{material}  (usado por: {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'O objeto "{object}" tem {count} compartimento(s) de material vazio(s)',
    'Object(s) with no materials at all: {objects}':
        'Objeto(s) sem nenhum material: {objects}',
    'No problems found.':
        'Nenhum problema encontrado.',
    'Found {count} problem(s), {materials} material(s) affected.':
        '{count} problema(s) encontrado(s), {materials} material(is) afetado(s).',
    'Full report: Text Editor > "{name}"':
        'Relatório completo: Editor de texto > "{name}"',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        'Nada novo para ligar: as texturas já estão ligadas, nenhuma textura correspondente foi encontrada junto às texturas de albedo, ou não há BSDF Pré-fundamentado.',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '{count} compartimento(s) de material duplicado(s) reduzido(s) em {meshes} malha(s).',
    '... and {count} more.':
        '… e mais {count}.',
    'Image Texture node "{node}" has no image':
        'O nó de textura de imagem "{node}" não tem imagem',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '{count} camada(s) de cores de vértices criada(s) em {objects} objeto(s).',
    'Kept the albedo texture in {count} of them.':
        'Textura de albedo mantida em {count} deles.',
    'Renamed {count} texture(s).':
        '{count} textura(s) renomeada(s).',
    '... and {count} more line(s).':
        '… e mais {count} linha(s).',
    'Image "{image}" can\'t be found at: {path}':
        'A imagem "{image}" não foi encontrada em: {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'O mapa UV "{name}" (nó "{node}") não existe em: {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'Modelo personalizado "{material}" aplicado a {count} material(is).',
    'Saved Node:':
        'Nó guardado:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'O atributo de cor "{name}" (nó "{node}") não existe em: {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'O atributo "{name}" (nó "{node}") não existe em: {objects}',
}
