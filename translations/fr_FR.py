"""French (fr_FR) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        'Les objets sélectionnés ne contiennent aucun matériau valide',
    'Info':
        'Infos',
    'Normal':
        'Normale',
    'Roughness':
        'Rugosité',
    'Metallic':
        'Métallique',
    'Ambient Occlusion':
        'Occlusion ambiante',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'Copie le nœud Texture image actif et le définit comme préréglage pour le précalcul.',
    'Copy':
        'Copier',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        'Colle le nœud cible de précalcul dans tous les matériaux des objets sélectionnés, avec les réglages de nœud copiés auparavant via le bouton « Copier »',
    'Paste':
        'Coller',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        'Supprime le nœud cible de précalcul, s’il existe, dans tous les matériaux des objets sélectionnés',
    'Delete':
        'Supprimer',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        'Assigne un nœud Carte UV à chaque texture image qui correspond au filtre saisi, dans tous les matériaux des objets sélectionnés',
    'Assign UV Map Node':
        'Assigner un nœud Carte UV',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        'Avec le nom de carte UV indiqué ci-dessus, remplace le nom de la carte UV de l’emplacement UV choisi, dans tous les objets sélectionnés. Si l’emplacement UV n’existe pas, une nouvelle carte UV portant ce nom est créée',
    'Overwrite UV Slot Name':
        'Remplacer le nom de l’emplacement UV',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        'Définit l’emplacement UV choisi ci-dessus comme emplacement « actif » dans tous les objets sélectionnés. Le nom de la carte UV n’est pas modifié',
    'Set UV Slot as Active':
        'Définir l’emplacement UV comme actif',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        'Assigne le nom de couleur de sommets ci-dessus à tous les nœuds Attribut de couleur, dans tous les matériaux des objets sélectionnés',
    'Assign Name to Color Nodes':
        'Assigner le nom aux nœuds de couleur',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        'Renomme l’emplacement de couleurs de sommets choisi dans tous les objets sélectionnés, avec le nom indiqué ci-dessus. Les objets sans cet emplacement sont ignorés',
    'Rename Vertex Color Slot':
        'Renommer l’emplacement de couleurs de sommets',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        'S’assure que chaque objet sélectionné a au moins autant d’emplacements de couleurs de sommets que le numéro choisi ci-dessus, en créant des calques vides si nécessaire. Les nouveaux calques utilisent le domaine et le type de données choisis ci-dessous',
    'Create Vertex Color Layer(s)':
        'Créer les calques de couleurs de sommets',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        'Convertit l’emplacement d’attribut de couleur choisi, dans tous les objets sélectionnés, vers le domaine et le type de données choisis ci-dessus. Les emplacements déjà conformes sont ignorés, de même que les objets sans l’emplacement choisi',
    'Convert Vertex Color Slot':
        'Convertir l’emplacement de couleurs de sommets',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        'Applique le mode de mélange choisi ci-dessus à tous les matériaux des objets sélectionnés, en réglant leur méthode de rendu et leurs nœuds alpha',
    'Set Blend Mode':
        'Définir le mode de mélange',
    'Stores the currently active, selected node as a template':
        'Enregistre le nœud actif sélectionné comme modèle',
    'Set as Template Node':
        'Définir comme nœud modèle',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        'Cherche tous les nœuds du même type dans tous les matériaux des objets sélectionnés, et y copie les réglages du nœud modèle. Le nœud modèle d’origine n’est pas modifié et doit toujours exister',
    'Unify Node Settings':
        'Unifier les réglages des nœuds',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        'Trouve tous les nœuds BSDF guidée ou shader Émission dans tous les matériaux des objets sélectionnés, et les remplace par le shader choisi ci-dessus',
    'Switch Shader':
        'Changer de shader',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        'Applique le modèle de matériau choisi à tous les matériaux des objets sélectionnés, en essayant de conserver la texture image d’albédo s’il y en a une',
    'Apply Material Template':
        'Appliquer le modèle de matériau',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'Définit le matériau actif comme modèle personnalisé. Sa configuration de nœuds peut ensuite être appliquée à d’autres matériaux avec l’option « Modèle personnalisé »',
    'Set Active Material as Template':
        'Définir le matériau actif comme modèle',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        'Trouve la texture diffuse de la face active et la sélectionne dans l’éditeur d’images',
    'Find Active Face Texture':
        'Trouver la texture de la face active',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        'Copie la texture diffuse de la face active et la garde en mémoire pour la coller dans le matériau d’une autre face',
    'Copy Active Face Texture':
        'Copier la texture de la face active',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        'Colle la texture diffuse copiée auparavant dans le matériau actif de la face active sélectionnée',
    'Paste Active Face Texture':
        'Coller la texture de la face active',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        'Trouve la texture diffuse de chaque matériau des objets sélectionnés, et renomme le matériau d’après le nom de la texture (sans l’extension de fichier). Les matériaux qui partagent une texture diffuse mais diffèrent par ailleurs sont numérotés (_2, _3, etc.). Les doublons exacts sont remplacés par le matériau qui porte déjà ce nom',
    'Copy Diffuse Texture to Material Name':
        'Copier la texture diffuse dans le nom du matériau',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        'Cherche dans les maillages sélectionnés les matériaux assignés ayant une caractéristique donnée, et isole les polygones correspondants dans un objet séparé (et, en option, dans une collection dédiée)',
    'Isolate by Material Trait':
        'Isoler selon une caractéristique du matériau',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        'Met à jour les réglages de suppression des faces arrières dans tous les matériaux des objets sélectionnés, selon les réglages ci-dessus',
    'Update Backface Culling':
        'Mettre à jour la suppression des faces arrières',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        'Renomme TOUTES les textures de ce fichier Blender en générant un hachage MD5 unique pour chacune',
    'Rename All Textures by Hash':
        'Renommer toutes les textures par hachage',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        'Vérifie tous les matériaux des objets sélectionnés pour détecter les problèmes courants : images manquantes, noms de carte UV ou d’attribut de couleur absents de l’objet, absence de sortie matériau et emplacements de matériau vides. Rien n’est modifié. Le rapport complet est écrit dans un texte de l’éditeur de texte',
    'Audit Materials':
        'Vérifier les matériaux',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        'Trouve les textures de normales, de rugosité, métalliques et d’occlusion ambiante qui accompagnent la texture d’albédo de chaque matériau (d’après le nom de fichier, p. ex. brick_n, brick_r, brick_m, brick_ao) et les connecte à la BSDF guidée, dans tous les matériaux des objets sélectionnés. Les entrées déjà connectées ne sont pas modifiées',
    'Hook Up Texture Sets':
        'Connecter les jeux de textures',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        'Trouve les matériaux des objets sélectionnés dont le contenu est identique – mêmes réglages, mêmes nœuds, mêmes valeurs, mêmes connexions et mêmes pixels de texture – et les fusionne en un seul. Les noms sont ignorés : « Brick » et « Brick.001 » ne sont fusionnés que s’ils sont réellement identiques, et des matériaux identiques aux noms sans rapport sont aussi fusionnés. Tous les utilisateurs d’un doublon dans ce fichier Blender passent au matériau conservé, et les emplacements de matériau qui contiennent le même matériau sont regroupés en un seul',
    'Merge Duplicate Materials':
        'Fusionner les matériaux en double',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'Nœuds',
    'Transparency & Backface Culling':
        'Transparence et faces arrières',
    'UV & Vertex Colors':
        'UV et couleurs de sommets',
    'Isolate':
        'Isoler',
    'Enable':
        'Activer',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'Active ou désactive la couleur décorative facultative du nœud cible de précalcul',
    'Color':
        'Couleur',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'Couleur du nœud cible de précalcul. Purement esthétique – elle rend simplement le nœud plus facile à repérer',
    'UV Map':
        'Carte UV',
    'Name of the UV map to set in the UV Map node':
        'Nom de la carte UV à définir dans le nœud Carte UV',
    'Filter':
        'Filtre',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'Seuls les nœuds Texture image utilisant ce format de fichier seront modifiés',
    'UV Slot':
        'Emplacement UV',
    'The UV Slot that will be modified by the buttons below':
        'L’emplacement UV modifié par les boutons ci-dessous',
    'UV Slot 1':
        'Emplacement UV 1',
    'The first UV slot in the object mesh(es)':
        'Le premier emplacement UV du ou des maillages de l’objet',
    'UV Slot 2':
        'Emplacement UV 2',
    'The second UV slot in the object mesh(es)':
        'Le deuxième emplacement UV du ou des maillages de l’objet',
    'Name':
        'Nom',
    'Name to set in the selected Vertex Color slot':
        'Nom à donner à l’emplacement de couleurs de sommets choisi',
    'Slot':
        'Emplacement',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        'L’emplacement de couleurs de sommets (calque d’attribut de couleur) modifié par les boutons ci-dessous. L’emplacement 1 est le premier calque du maillage',
    'Domain':
        'Domaine',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'Le domaine vers lequel le bouton « Convertir l’emplacement de couleurs de sommets » convertit l’emplacement choisi',
    'Vertex':
        'Sommet',
    'One color per vertex':
        'Une couleur par sommet',
    'Face Corner':
        'Coin de la face',
    'One color per face corner, allowing hard color splits between faces':
        'Une couleur par coin de face, ce qui permet des séparations de couleur nettes entre les faces',
    'Data Type':
        'Type de données',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'Le type de données vers lequel le bouton « Convertir l’emplacement de couleurs de sommets » convertit l’emplacement choisi',
    '32-bit floating point color per channel - recommended for baked HDR light':
        'Couleur flottante 32 bits par canal – recommandée pour l’éclairage HDR précalculé',
    'Byte Color':
        'Couleur (octet)',
    '8-bit integer color per channel - the most common format for game engines':
        'Couleur entière 8 bits par canal – le format le plus courant pour les moteurs de jeu',
    'Blend Mode':
        'Mode de mélange',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        'Le mode de mélange à définir dans les matériaux. Alpha Blend utilise la méthode de rendu « Mélangé ». Opaque et Alpha Clip utilisent « Bruité »',
    'Opaque':
        'Opaque',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        'Aucune transparence. Toute connexion à l’entrée « Alpha » de la BSDF guidée est supprimée (valeur remise à 1,0), et toute configuration Shader de mélange + BSDF transparence est réduite à une connexion directe du shader',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'Les pixels sont soit transparents à 100 %, soit opaques à 100 %',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'Les pixels peuvent être transparents de 0 à 100 %',
    'Only materials that satisfy this filter will be modified':
        'Seuls les matériaux qui satisfont ce filtre seront modifiés',
    'None':
        'Aucun',
    'No filter. All materials will be modified':
        'Aucun filtre. Tous les matériaux seront modifiés',
    'Principled BSDF Alpha':
        'Alpha de la BSDF guidée',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'Le matériau doit contenir un nœud BSDF guidée dont l’entrée « Alpha » est soit connectée à un autre nœud, soit inférieure à 1,000',
    'Transparent BSDF':
        'BSDF transparence',
    'There must be at least one Transparent BSDF in the material':
        'Le matériau doit contenir au moins une BSDF transparence',
    'Clip Threshold':
        'Seuil de coupure',
    'This setting is used only by Alpha Clip':
        'Ce réglage n’est utilisé que par Alpha Clip',
    'Copied Node':
        'Nœud copié',
    'The name of the node from which settings were copied':
        'Le nom du nœud dont les réglages ont été copiés',
    'Copied Node Type':
        'Type du nœud copié',
    'The type of the node from which settings were copied':
        'Le type du nœud dont les réglages ont été copiés',
    'Copied Node Material':
        'Matériau du nœud copié',
    'The name of the material containing the node from which settings were copied':
        'Le nom du matériau contenant le nœud dont les réglages ont été copiés',
    'Label Filter':
        'Filtre de libellé',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        'Si renseigné, le bouton Unifier n’affecte que les nœuds portant ce libellé personnalisé. Sensible à la casse ! Laissez vide pour modifier TOUS les nœuds du même type que le nœud modèle',
    'Shader':
        'Shader',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        'Le shader à utiliser dans tous les matériaux des objets sélectionnés. Par exemple, si vous choisissez BSDF guidée, tous les nœuds Émission seront remplacés par des BSDF guidées',
    'Emission':
        'Émission',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'Shader pleine lumière / sans ombrage – non affecté par l’éclairage de la scène',
    'Principled BSDF':
        'BSDF guidée',
    'Standard shader in Blender, affected by scene lighting':
        'Shader standard de Blender, affecté par l’éclairage de la scène',
    'Copied Texture Name':
        'Nom de la texture copiée',
    'The name of the active image texture copied from a selected face':
        'Le nom de la texture image active copiée depuis une face sélectionnée',
    'Template':
        'Modèle',
    'The node graph template to apply to all materials in all selected objects':
        'Le modèle de graphe de nœuds à appliquer à tous les matériaux des objets sélectionnés',
    'Emissive + Color + Texture':
        'Émissif + couleur + texture',
    'Blends vertex color onto texture, if one exists':
        'Mélange la couleur de sommets sur la texture, s’il y en a une',
    'Emissive + Color':
        'Émissif + couleur',
    'Ignores image textures completely':
        'Ignore complètement les textures images',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + couleur + texture',
    'Transparency via alpha clip, and emission':
        'Transparence par alpha clip, et émission',
    'Additive + Color + Texture':
        'Additif + couleur + texture',
    'Combines transparency and emission for an additive effect':
        'Combine transparence et émission pour un effet additif',
    'Additive + Color':
        'Additif + couleur',
    'Principled + Texture':
        'BSDF guidée + texture',
    'Principled shading, with texture':
        'Ombrage BSDF guidée, avec texture',
    'Principled + Color':
        'BSDF guidée + couleur',
    'Principled shading, with vertex color':
        'Ombrage BSDF guidée, avec couleur de sommets',
    'HDR Lightmap':
        'Lightmap HDR',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        'Émissif, mais avec une lightmap HDR appliquée pour l’éclairage précalculé. La carte UV de votre HDR doit s’appeler « lightmap », et le nom de fichier de votre HDR doit contenir « light_ », « .hdr » ou « .exr » pour être détecté automatiquement',
    'HDR Lightmap with Alpha':
        'Lightmap HDR avec alpha',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'Identique au modèle Lightmap HDR, mais avec de la transparence, via le canal alpha de la texture diffuse/albédo',
    'Mirror UV':
        'Miroir UV',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'Effet miroir / ping-pong appliqué à toutes les cartes UV, sur les axes X et Y',
    'Unmirror UV':
        'Retirer le miroir UV',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'Retire l’effet miroir / ping-pong de toutes les cartes UV, sur les axes X et Y',
    'Custom Template':
        'Modèle personnalisé',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        'Copie le graphe de nœuds du matériau choisi ci-dessous sur les autres matériaux, en conservant la texture diffuse/albédo propre à chaque matériau',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        'Le matériau dont le graphe de nœuds est utilisé par l’option « Modèle personnalisé ». L’emplacement de la texture diffuse/albédo est détecté automatiquement, ou vous pouvez le désigner vous-même en donnant le libellé « Albedo » à un nœud Texture image. Les modifications ultérieures de ce matériau sont prises en compte la prochaine fois que le modèle est appliqué',
    'Skip Texture':
        'Ignorer la texture',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'Toute texture dont le nom de fichier contient ce texte ne sera PAS assignée dans les textures images lors de l’application d’un modèle de matériau (facultatif – laissez vide si inutile)',
    'Camera':
        'Caméra',
    'Affects whether backface culling is enabled for the active camera':
        'Détermine si la suppression des faces arrières est activée pour la caméra active',
    'Shadow':
        'Ombre',
    'Affects whether backface culling is enabled for shadows':
        'Détermine si la suppression des faces arrières est activée pour les ombres',
    'Light Probe Volume':
        'Volume de sonde d’éclairage',
    'Affects whether backface culling is enabled for light probe volume capture':
        'Détermine si la suppression des faces arrières est activée pour la capture des volumes de sonde d’éclairage',
    'Isolate to Collection':
        'Isoler dans une collection',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        'Si activé, les maillages isolés sont déplacés dans une collection séparée pour les retrouver plus facilement',
    'Trait':
        'Caractéristique',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        'La caractéristique à rechercher dans les matériaux, afin d’isoler leurs faces assignées dans un objet séparé',
    'Transparent':
        'Transparent',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'Le matériau utilise la transparence alpha, via une BSDF transparence ou l’entrée alpha de la BSDF guidée.',
    'Emissive':
        'Émissif',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'Le matériau utilise un shader Émission ou l’entrée Émission de la BSDF guidée',
    'Animated':
        'Animé',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'Le matériau utilise un nœud Séquence d’images, ou contient des données d’animation issues d’images clés et/ou de contrôleurs',
    '{names} and {count} more':
        '{names} et {count} de plus',
    'Created bake target in {count} material(s).':
        'Cible de précalcul créée dans {count} matériau(x).',
    'Deleted {count} bake target node(s).':
        '{count} nœud(s) cible de précalcul supprimé(s).',
    'Created and assigned {count} UV Map node(s).':
        '{count} nœud(s) Carte UV créé(s) et assigné(s).',
    'Renamed the UV map layer for {count} object(s).':
        'Calque de carte UV renommé pour {count} objet(s).',
    'Set the active UV slot for {count} object(s).':
        'Emplacement UV actif défini pour {count} objet(s).',
    'Assigned vertex color layer in {count} material(s).':
        'Calque de couleurs de sommets assigné dans {count} matériau(x).',
    'Renamed vertex color slot in {count} object(s).':
        'Emplacement de couleurs de sommets renommé dans {count} objet(s).',
    'Converted color attribute slot in {count} object(s).':
        'Emplacement d’attribut de couleur converti dans {count} objet(s).',
    'Updated alpha settings for {count} material(s).':
        'Réglages alpha mis à jour pour {count} matériau(x).',
    'Applied unified node settings in {count} material(s).':
        'Réglages de nœuds unifiés appliqués dans {count} matériau(x).',
    'Switched shader in {count} material(s).':
        'Shader changé dans {count} matériau(x).',
    'Applied template to {count} material(s).':
        'Modèle appliqué à {count} matériau(x).',
    'Renamed {count} material(s).':
        '{count} matériau(x) renommé(s).',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        '{count} matériau(x) avec la caractéristique « {trait} » isolé(s) dans {objects} objet(s) séparé(s).',
    'Updated backface culling settings in {count} material(s).':
        'Réglages de suppression des faces arrières mis à jour dans {count} matériau(x).',
    'Audited {count} material(s) on {objects} object(s).':
        '{count} matériau(x) vérifié(s) sur {objects} objet(s).',
    'Material Audit':
        'Vérification des matériaux',
    'Hooked up textures in {count} of {total} material(s).':
        'Textures connectées dans {count} matériau(x) sur {total}.',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        '{count} matériau(x) en double fusionné(s) en {kept} matériau(x).',
    'Node Unify':
        'Unification de nœuds',
    'Bake Target Node':
        'Nœud cible de précalcul',
    'Material Templates':
        'Modèles de matériaux',
    'Texture Sets':
        'Jeux de textures',
    'Transparency':
        'Transparence',
    'Backface Culling':
        'Suppression des faces arrières',
    'Vertex Colors':
        'Couleurs de sommets',
    'Has no nodes':
        'N’a aucun nœud',
    'Has no Material Output node':
        'N’a pas de nœud Sortie matériau',
    'Select a mesh object that has a material with nodes first':
        'Sélectionnez d’abord un objet maillage dont le matériau utilise des nœuds',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        'Aucun nœud Texture image actif avec une image chargée. Cliquez d’abord sur un nœud Texture image pour le rendre actif',
    'Copied "{image}" as the Bake Target.':
        '« {image} » copiée comme cible de précalcul.',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'Aucune cible de précalcul n’est définie. Utilisez d’abord le bouton « Copier » pour en définir une.',
    'The previously copied Bake Target image texture can no longer be found.':
        'La texture image cible de précalcul copiée auparavant est introuvable.',
    'There is no active node. Click on a node to set one as active':
        'Aucun nœud actif. Cliquez sur un nœud pour le rendre actif',
    'Set "{node}" as the template node.':
        '« {node} » défini comme nœud modèle.',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'Vous n’avez pas encore défini de modèle. Utilisez le bouton « Définir comme nœud modèle » pour en définir un.',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'Le matériau parent du nœud modèle n’existe plus. Utilisez le bouton « Définir comme nœud modèle » pour en définir un nouveau',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'Le nœud modèle n’existe plus. Utilisez le bouton « Définir comme nœud modèle » pour en définir un nouveau',
    'The active face has no material with nodes assigned to it.':
        'Aucun matériau avec des nœuds n’est assigné à la face active.',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'Aucune texture trouvée. Vérifiez que l’objet actif a au moins 1 matériau avec au moins 1 texture assignée. Passez ensuite en mode édition, sélectionnez une face et relancez l’opération',
    'Copied texture "{image}".':
        'Texture « {image} » copiée.',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'Aucune texture n’a encore été copiée. Utilisez d’abord « Copier la texture de la face active ».',
    'The copied texture "{image}" can no longer be found.':
        'La texture copiée « {image} » est introuvable.',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        'Aucun nœud Texture image trouvé. Vérifiez que l’objet actif a au moins 1 matériau avec au moins 1 nœud Texture image dans son arbre de nœuds.',
    'No diffuse textures were found in the selected materials':
        'Aucune texture diffuse trouvée dans les matériaux sélectionnés',
    'No textures found.':
        'Aucune texture trouvée.',
    'No duplicates found among {count} material(s).':
        'Aucun doublon trouvé parmi {count} matériau(x).',
    'Nothing is connected to the Material Output node':
        'Rien n’est connecté au nœud Sortie matériau',
    'Select at least one mesh object first':
        'Sélectionnez d’abord au moins un objet maillage',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        '{count} objet(s) ignoré(s) – l’emplacement {slot} n’existe pas.',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        'Utilisez « Créer les calques de couleurs de sommets » pour ajouter d’abord les emplacements manquants.',
    'Data type: {type} / Domain: {domain}':
        'Type de données : {type} / Domaine : {domain}',
    '{count} object(s) already matched the chosen combination.':
        '{count} objet(s) correspondai(en)t déjà à la combinaison choisie.',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'Aucun modèle personnalisé n’a encore été défini. Utilisez le bouton « Définir le matériau actif comme modèle », ou choisissez un matériau dans le champ « Modèle personnalisé »',
    'The custom template material "{material}" has no nodes.':
        'Le matériau modèle personnalisé « {material} » n’a aucun nœud.',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        'Le seul matériau sélectionné est le modèle personnalisé lui-même. Sélectionnez des objets avec d’autres matériaux auxquels l’appliquer',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '« {material} » défini comme modèle personnalisé. Emplacement de la texture d’albédo : nœud « {node} ».',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '« {material} » défini comme modèle personnalisé. Il n’a aucun nœud Texture image, donc aucune texture d’albédo ne sera conservée.',
    'Replaced {count} duplicate material(s).':
        '{count} matériau(x) en double remplacé(s).',
    'Selected trait has already been fully isolated in the selected object(s).':
        'La caractéristique choisie a déjà été entièrement isolée dans les objets sélectionnés.',
    'There are no textures in this Blender file':
        'Ce fichier Blender ne contient aucune texture',
    'Removed {count} duplicate texture(s).':
        '{count} texture(s) en double supprimée(s).',
    '{material}  (used by: {objects})':
        '{material}  (utilisé par : {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'L’objet « {object} » a {count} emplacement(s) de matériau vide(s)',
    'Object(s) with no materials at all: {objects}':
        'Objet(s) sans aucun matériau : {objects}',
    'No problems found.':
        'Aucun problème trouvé.',
    'Found {count} problem(s), {materials} material(s) affected.':
        '{count} problème(s) trouvé(s), {materials} matériau(x) concerné(s).',
    'Full report: Text Editor > "{name}"':
        'Rapport complet : Éditeur de texte > « {name} »',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        'Rien de nouveau à connecter : les textures sont déjà connectées, aucune texture correspondante n’a été trouvée à côté des textures d’albédo, ou il n’y a pas de BSDF guidée.',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        '{count} emplacement(s) de matériau en double regroupé(s) sur {meshes} maillage(s).',
    '... and {count} more.':
        '… et {count} de plus.',
    'Image Texture node "{node}" has no image':
        'Le nœud Texture image « {node} » n’a pas d’image',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        '{count} calque(s) de couleurs de sommets créé(s) sur {objects} objet(s).',
    'Kept the albedo texture in {count} of them.':
        'Texture d’albédo conservée dans {count} d’entre eux.',
    'Renamed {count} texture(s).':
        '{count} texture(s) renommée(s).',
    '... and {count} more line(s).':
        '… et {count} ligne(s) de plus.',
    'Image "{image}" can\'t be found at: {path}':
        'Image « {image} » introuvable à l’emplacement : {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'La carte UV « {name} » (nœud « {node} ») n’existe pas sur : {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'Modèle personnalisé « {material} » appliqué à {count} matériau(x).',
    'Saved Node:':
        'Nœud enregistré :',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'L’attribut de couleur « {name} » (nœud « {node} ») n’existe pas sur : {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'L’attribut « {name} » (nœud « {node} ») n’existe pas sur : {objects}',
}
