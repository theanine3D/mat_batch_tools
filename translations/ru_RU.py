"""Russian (ru_RU) translations of Material Batch Tools. Keys are the English text used in the add-on.
Text in {braces} is filled in by the add-on and must be kept as is."""

TRANSLATIONS = {
    'There are no valid materials in the selected objects':
        'В выделенных объектах нет подходящих материалов',
    'Info':
        'Информация',
    'Normal':
        'Нормаль',
    'Roughness':
        'Шероховатость',
    'Metallic':
        'Металлик',
    'Ambient Occlusion':
        'Окружающая окклюзия',
    'Copy the currently active Image Texture node and set it as a preset for baking.':
        'Копирует активную ноду текстуры изображения и задаёт её как пресет для запекания.',
    'Copy':
        'Копировать',
    'Paste the Bake Target Node in all materials in selected objects, using the node settings previously copied with Copy button':
        'Вставляет ноду цели запекания во все материалы выделенных объектов, используя настройки ноды, ранее скопированные кнопкой «Копировать»',
    'Paste':
        'Вставить',
    'Delete the Bake Target Node, if present, in all materials in selected objects':
        'Удаляет ноду цели запекания, если она есть, во всех материалах выделенных объектов',
    'Delete':
        'Удалить',
    'Assign a UV Map node to any Image Texture that satisfies the entered Filter, in all materials in selected objects':
        'Назначает ноду UV-карты каждой текстуре изображения, подходящей под введённый фильтр, во всех материалах выделенных объектов',
    'Assign UV Map Node':
        'Назначить ноду UV-карты',
    "Using the specified UV Map name above, this button will overwrite the name of the UV Map in the specified UV slot, in all selected objects. If UV Map slot doesn't exist, a new UV Map will be created with that name":
        'Используя указанное выше имя UV-карты, перезаписывает имя UV-карты в выбранном UV-слоте во всех выделенных объектах. Если UV-слота нет, создаётся новая UV-карта с этим именем',
    'Overwrite UV Slot Name':
        'Перезаписать имя UV-слота',
    "Sets the currently selected UV Slot above as the 'active' slot in all selected objects. Does not modify the UV map name":
        'Делает выбранный выше UV-слот «активным» во всех выделенных объектах. Имя UV-карты не изменяется',
    'Set UV Slot as Active':
        'Сделать UV-слот активным',
    'Assign the Vertex Color name above to all Color Attribute nodes, in all materials in selected objects':
        'Назначает указанное выше имя цвета вершин всем нодам атрибута цвета во всех материалах выделенных объектов',
    'Assign Name to Color Nodes':
        'Назначить имя нодам цвета',
    "Rename the selected Vertex Color slot in all selected objects, using the name specified above. Objects that don't have that slot are skipped":
        'Переименовывает выбранный слот цвета вершин во всех выделенных объектах, используя указанное выше имя. Объекты без этого слота пропускаются',
    'Rename Vertex Color Slot':
        'Переименовать слот цвета вершин',
    'Ensures every selected object has at least as many Vertex Color slots as the slot number selected above, creating placeholder layers where needed. New layers use the Domain and Data Type chosen below':
        'Гарантирует, что у каждого выделенного объекта не меньше слотов цвета вершин, чем выбранный выше номер слота, создавая при необходимости слои-заполнители. Новые слои используют домен и тип данных, выбранные ниже',
    'Create Vertex Color Layer(s)':
        'Создать слой(и) цвета вершин',
    "Converts the selected Color Attribute slot in all selected objects to the Domain and Data Type chosen above. Slots that already match are skipped, as are objects that don't have the selected slot":
        'Преобразует выбранный слот атрибута цвета во всех выделенных объектах в домен и тип данных, выбранные выше. Уже совпадающие слоты пропускаются, как и объекты без выбранного слота',
    'Convert Vertex Color Slot':
        'Преобразовать слот цвета вершин',
    'Applies the currently selected Blend Mode above to all materials, in all selected objects, by setting their Render Method and alpha nodes':
        'Применяет выбранный выше режим смешивания ко всем материалам выделенных объектов, настраивая их метод рендеринга и альфа-ноды',
    'Set Blend Mode':
        'Задать режим смешивания',
    'Stores the currently active, selected node as a template':
        'Сохраняет активную выделенную ноду как шаблон',
    'Set as Template Node':
        'Сделать нодой-шаблоном',
    "Searches for all nodes of the same type, in all materials on selected objects, and copies the template node's settings into those other nodes' settings. The original template node is not modified and must still exist":
        'Ищет все ноды того же типа во всех материалах выделенных объектов и копирует в них настройки ноды-шаблона. Исходная нода-шаблон не изменяется и должна продолжать существовать',
    'Unify Node Settings':
        'Унифицировать настройки нод',
    'Finds all Principled BSDF or Emission shader nodes, in all materials in all selected objects, and switches them to the shader selected above':
        'Находит все ноды «Принципиальный BSDF» и шейдера излучения во всех материалах выделенных объектов и заменяет их на выбранный выше шейдер',
    'Switch Shader':
        'Сменить шейдер',
    'Applies the selected material template, to all materials in all selected objects, while attempting to retain the albedo image texture if one exists':
        'Применяет выбранный шаблон материала ко всем материалам выделенных объектов, стараясь сохранить текстуру альбедо, если она есть',
    'Apply Material Template':
        'Применить шаблон материала',
    "Sets the active material as the Custom Template. Its node setup can then be applied to other materials with the 'Custom Template' option":
        'Делает активный материал пользовательским шаблоном. Затем его набор нод можно применить к другим материалам с помощью варианта «Пользовательский шаблон»',
    'Set Active Material as Template':
        'Сделать активный материал шаблоном',
    'Finds the diffuse texture assigned to the current active face, and selects it in the Image Editor':
        'Находит диффузную текстуру активной грани и выбирает её в редакторе изображений',
    'Find Active Face Texture':
        'Найти текстуру активной грани',
    "Copies the diffuse texture assigned to the current active face, and stores it for pasting in another face's material":
        'Копирует диффузную текстуру активной грани и запоминает её для вставки в материал другой грани',
    'Copy Active Face Texture':
        'Копировать текстуру активной грани',
    "Pastes the previously copied diffuse texture into the selected, active face's active material":
        'Вставляет ранее скопированную диффузную текстуру в активный материал выделенной активной грани',
    'Paste Active Face Texture':
        'Вставить текстуру активной грани',
    "Finds the diffuse texture of every material in the selected objects, and renames the material to the texture's name (minus the file extension). Materials that share a diffuse texture but differ in other ways are numbered (_2, _3, etc). Exact duplicates are replaced by the material that already has the name":
        'Находит диффузную текстуру каждого материала в выделенных объектах и переименовывает материал по имени текстуры (без расширения файла). Материалы с одной и той же диффузной текстурой, но в остальном разные, нумеруются (_2, _3 и т. д.). Точные дубликаты заменяются материалом, у которого уже есть это имя',
    'Copy Diffuse Texture to Material Name':
        'Скопировать диффузную текстуру в имя материала',
    'Searches any currently selected meshes for assigned materials with a specific trait, and isolates those polygons into a separate object (and optionally, a dedicated collection)':
        'Ищет в выделенных мешах назначенные материалы с определённым признаком и выделяет эти полигоны в отдельный объект (и, по желанию, в отдельную коллекцию)',
    'Isolate by Material Trait':
        'Изолировать по признаку материала',
    'Updates the backface culling settings in all materials in all selected objects, based on the settings above':
        'Обновляет настройки скрытия задних граней во всех материалах выделенных объектов согласно настройкам выше',
    'Update Backface Culling':
        'Обновить скрытие задних граней',
    'Rename ALL textures in this Blender file by generating a unique MD5-generated hash for each texture':
        'Переименовывает ВСЕ текстуры в этом файле Blender, создавая для каждой уникальный MD5-хеш',
    'Rename All Textures by Hash':
        'Переименовать все текстуры по хешу',
    "Checks all materials in all selected objects for common problems: missing images, UV map or color attribute names that don't exist on the object, no Material Output, and empty material slots. Nothing is modified. The full report is written to a text in the Text Editor":
        'Проверяет все материалы выделенных объектов на типичные проблемы: отсутствующие изображения, имена UV-карт или атрибутов цвета, которых нет у объекта, отсутствие вывода материала и пустые слоты материалов. Ничего не изменяется. Полный отчёт записывается в текст в текстовом редакторе',
    'Audit Materials':
        'Проверить материалы',
    "Finds the normal, roughness, metallic and ambient occlusion textures that belong to each material's albedo texture (by filename, e.g. brick_n, brick_r, brick_m, brick_ao) and connects them to the Principled BSDF, in all materials in all selected objects. Inputs that are already connected are left alone":
        'Находит текстуры нормалей, шероховатости, металличности и окружающей окклюзии, относящиеся к текстуре альбедо каждого материала (по имени файла, например brick_n, brick_r, brick_m, brick_ao), и подключает их к принципиальному BSDF во всех материалах выделенных объектов. Уже подключённые входы не изменяются',
    'Hook Up Texture Sets':
        'Подключить наборы текстур',
    "Finds materials in the selected objects that are identical in content - same settings, same nodes, same values, same connections and same texture pixels - and merges them into one. Names are ignored, so 'Brick' and 'Brick.001' are only merged if they really are the same, while identical materials with unrelated names are merged too. Every user of a duplicate in this Blender file is switched to the kept material, and material slots that end up holding the same material are collapsed into one":
        'Находит в выделенных объектах материалы с одинаковым содержимым — те же настройки, ноды, значения, соединения и пиксели текстур — и объединяет их в один. Имена не учитываются: «Brick» и «Brick.001» объединяются, только если они действительно одинаковые, а одинаковые материалы с несвязанными именами тоже объединяются. Все пользователи дубликата в этом файле Blender переключаются на оставленный материал, а слоты материалов, в которых оказался один и тот же материал, сводятся в один',
    'Merge Duplicate Materials':
        'Объединить дубликаты материалов',
    'Material Batch Tools':
        'Material Batch Tools',
    'Nodes':
        'Ноды',
    'Transparency & Backface Culling':
        'Прозрачность и задние грани',
    'UV & Vertex Colors':
        'UV и цвета вершин',
    'Isolate':
        'Изолировать',
    'Enable':
        'Включить',
    'Enable or disable the optional color decoration for the Bake Target Node':
        'Включает или выключает необязательную цветовую пометку для ноды цели запекания',
    'Color':
        'Цвет',
    'Color to use for the Bake Target Node. This is purely cosmetic - it just makes the node easier to find':
        'Цвет ноды цели запекания. Чисто косметический — просто помогает быстрее найти ноду',
    'UV Map':
        'UV-карта',
    'Name of the UV map to set in the UV Map node':
        'Имя UV-карты, задаваемое в ноде UV-карты',
    'Filter':
        'Фильтр',
    'Only the Image Texture nodes that are set to this file format will be modified':
        'Изменены будут только ноды текстуры изображения с этим форматом файла',
    'UV Slot':
        'UV-слот',
    'The UV Slot that will be modified by the buttons below':
        'UV-слот, который изменяют кнопки ниже',
    'UV Slot 1':
        'UV-слот 1',
    'The first UV slot in the object mesh(es)':
        'Первый UV-слот в меше (мешах) объекта',
    'UV Slot 2':
        'UV-слот 2',
    'The second UV slot in the object mesh(es)':
        'Второй UV-слот в меше (мешах) объекта',
    'Name':
        'Имя',
    'Name to set in the selected Vertex Color slot':
        'Имя, задаваемое выбранному слоту цвета вершин',
    'Slot':
        'Слот',
    'The Vertex Color slot (color attribute layer) that will be modified by the buttons below. Slot 1 is the first layer in the mesh':
        'Слот цвета вершин (слой атрибута цвета), который изменяют кнопки ниже. Слот 1 — первый слой в меше',
    'Domain':
        'Домен',
    "The domain that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'Домен, в который кнопка «Преобразовать слот цвета вершин» преобразует выбранный слот',
    'Vertex':
        'Вершина',
    'One color per vertex':
        'Один цвет на вершину',
    'Face Corner':
        'Угол грани',
    'One color per face corner, allowing hard color splits between faces':
        'Один цвет на угол грани, что позволяет делать резкие цветовые переходы между гранями',
    'Data Type':
        'Тип данных',
    "The data type that the 'Convert Vertex Color Slot' button will convert the selected slot to":
        'Тип данных, в который кнопка «Преобразовать слот цвета вершин» преобразует выбранный слот',
    '32-bit floating point color per channel - recommended for baked HDR light':
        '32-битный цвет с плавающей запятой на канал — рекомендуется для запечённого HDR-освещения',
    'Byte Color':
        'Байтовый цвет',
    '8-bit integer color per channel - the most common format for game engines':
        '8-битный целочисленный цвет на канал — самый распространённый формат для игровых движков',
    'Blend Mode':
        'Режим смешивания',
    "The blend mode to set in the material(s). Alpha Blend uses the 'Blended' Render Method. Opaque and Alpha Clip use 'Dithered'":
        'Режим смешивания, задаваемый в материалах. Alpha Blend использует метод рендеринга «Смешанный». Непрозрачный и Alpha Clip используют «Колебание»',
    'Opaque':
        'Непрозрачный',
    "No transparency. Any Principled BSDF 'Alpha' input connection will be removed (value reset to 1.0), and any Mix Shader + Transparent BSDF setup will be collapsed into a direct shader connection":
        'Без прозрачности. Любое подключение ко входу «Альфа» принципиального BSDF удаляется (значение сбрасывается на 1,0), а любая связка «Смешивающий шейдер + Прозрачный BSDF» сводится к прямому подключению шейдера',
    'Alpha Clip':
        'Alpha Clip',
    'Pixels will be either 100 percent transparent or 100 percent opaque':
        'Пиксели будут либо полностью прозрачными, либо полностью непрозрачными',
    'Alpha Blend':
        'Alpha Blend',
    'Pixels will be anywhere between 0 to 100 percent transparent':
        'Пиксели могут иметь любую прозрачность от 0 до 100 процентов',
    'Only materials that satisfy this filter will be modified':
        'Изменены будут только материалы, удовлетворяющие этому фильтру',
    'None':
        'Нет',
    'No filter. All materials will be modified':
        'Без фильтра. Изменены будут все материалы',
    'Principled BSDF Alpha':
        'Альфа принципиального BSDF',
    'There must be a Principled node in the material, and its "Alpha" input is either connected to another node or is less than 1.000':
        'В материале должна быть нода «Принципиальный BSDF», у которой вход «Альфа» подключён к другой ноде или меньше 1,000',
    'Transparent BSDF':
        'Прозрачный BSDF',
    'There must be at least one Transparent BSDF in the material':
        'В материале должен быть хотя бы один прозрачный BSDF',
    'Clip Threshold':
        'Порог обрезания',
    'This setting is used only by Alpha Clip':
        'Эта настройка используется только режимом Alpha Clip',
    'Copied Node':
        'Скопированная нода',
    'The name of the node from which settings were copied':
        'Имя ноды, настройки которой были скопированы',
    'Copied Node Type':
        'Тип скопированной ноды',
    'The type of the node from which settings were copied':
        'Тип ноды, настройки которой были скопированы',
    'Copied Node Material':
        'Материал скопированной ноды',
    'The name of the material containing the node from which settings were copied':
        'Имя материала, содержащего ноду, настройки которой были скопированы',
    'Label Filter':
        'Фильтр по метке',
    'If specified, the Unify button will only affect any nodes that have this custom label. Case sensitive! Leave blank if you want to alter ALL nodes of the same type as the template node':
        'Если указано, кнопка «Унифицировать» затронет только ноды с этой пользовательской меткой. Регистр учитывается! Оставьте пустым, чтобы изменить ВСЕ ноды того же типа, что и нода-шаблон',
    'Shader':
        'Шейдер',
    'The shader to switch in all materials in all selected objects to. For example, if you select Principled, any Emission nodes will be switched to Principled':
        'Шейдер, на который будут заменены шейдеры во всех материалах выделенных объектов. Например, если выбрать «Принципиальный BSDF», все ноды излучения будут заменены на него',
    'Emission':
        'Излучение',
    'Fullbright / shadeless shader - not affected by scene lighting':
        'Полностью освещённый / без затенения — не зависит от освещения сцены',
    'Principled BSDF':
        'Принципиальный BSDF',
    'Standard shader in Blender, affected by scene lighting':
        'Стандартный шейдер Blender, зависит от освещения сцены',
    'Copied Texture Name':
        'Имя скопированной текстуры',
    'The name of the active image texture copied from a selected face':
        'Имя активной текстуры изображения, скопированной с выделенной грани',
    'Template':
        'Шаблон',
    'The node graph template to apply to all materials in all selected objects':
        'Шаблон набора нод, применяемый ко всем материалам выделенных объектов',
    'Emissive + Color + Texture':
        'Излучение + цвет + текстура',
    'Blends vertex color onto texture, if one exists':
        'Смешивает цвет вершин с текстурой, если она есть',
    'Emissive + Color':
        'Излучение + цвет',
    'Ignores image textures completely':
        'Полностью игнорирует текстуры изображений',
    'Alpha Clip + Color + Texture':
        'Alpha Clip + цвет + текстура',
    'Transparency via alpha clip, and emission':
        'Прозрачность через alpha clip и излучение',
    'Additive + Color + Texture':
        'Добавление + цвет + текстура',
    'Combines transparency and emission for an additive effect':
        'Сочетает прозрачность и излучение для аддитивного эффекта',
    'Additive + Color':
        'Добавление + цвет',
    'Principled + Texture':
        'Принципиальный + текстура',
    'Principled shading, with texture':
        'Принципиальное затенение с текстурой',
    'Principled + Color':
        'Принципиальный + цвет',
    'Principled shading, with vertex color':
        'Принципиальное затенение с цветом вершин',
    'HDR Lightmap':
        'HDR-лайтмап',
    "Emissive but with an HDR lightmap applied for baked lighting. Your HDR's UV map must be named 'lightmap', and your HDR's filename must contain either 'light_', '.hdr' or '.exr' to be detected automatically":
        'Излучение, но с HDR-лайтмапом для запечённого освещения. UV-карта вашего HDR должна называться «lightmap», а имя файла HDR должно содержать «light_», «.hdr» или «.exr», чтобы он определялся автоматически',
    'HDR Lightmap with Alpha':
        'HDR-лайтмап с альфой',
    "Same as the HDR Lightmap template, but with transparency, using the diffuse/albedo texture's alpha channel":
        'То же, что шаблон «HDR-лайтмап», но с прозрачностью из альфа-канала диффузной текстуры/альбедо',
    'Mirror UV':
        'Отразить UV',
    'Mirroring / ping pong effect applied to any UV Maps, on both X and Y axis':
        'Эффект зеркала / пинг-понга для всех UV-карт по осям X и Y',
    'Unmirror UV':
        'Убрать отражение UV',
    'Removes the mirror / ping pong effect from any UV Maps, on both X and Y axis':
        'Убирает эффект зеркала / пинг-понга со всех UV-карт по осям X и Y',
    'Custom Template':
        'Пользовательский шаблон',
    "Copies the node graph of the material chosen below onto the other materials, while keeping each material's own diffuse/albedo texture":
        'Копирует набор нод выбранного ниже материала в остальные материалы, сохраняя у каждого материала его собственную диффузную текстуру/альбедо',
    "The material whose node graph is used by the 'Custom Template' option. The diffuse/albedo texture slot is detected automatically, or you can mark it yourself by giving an Image Texture node the label 'Albedo'. Later changes to this material are picked up the next time the template is applied":
        'Материал, набор нод которого используется вариантом «Пользовательский шаблон». Слот диффузной текстуры/альбедо определяется автоматически, либо его можно отметить вручную, дав ноде текстуры изображения метку «Albedo». Последующие изменения этого материала учитываются при следующем применении шаблона',
    'Skip Texture':
        'Пропускать текстуру',
    'Any texture containing this string in its filename will NOT be assigned in any image texture when applying a material template (optional - leave blank if unneeded)':
        'Текстуры, в имени файла которых есть эта строка, НЕ будут назначаться в текстуры изображений при применении шаблона материала (необязательно — оставьте пустым, если не нужно)',
    'Camera':
        'Камера',
    'Affects whether backface culling is enabled for the active camera':
        'Определяет, включено ли скрытие задних граней для активной камеры',
    'Shadow':
        'Тень',
    'Affects whether backface culling is enabled for shadows':
        'Определяет, включено ли скрытие задних граней для теней',
    'Light Probe Volume':
        'Световой зонд «объём»',
    'Affects whether backface culling is enabled for light probe volume capture':
        'Определяет, включено ли скрытие задних граней при захвате световых зондов-объёмов',
    'Isolate to Collection':
        'Изолировать в коллекцию',
    'If enabled, any isolated meshes are moved to a separate collection for easier finding':
        'Если включено, изолированные меши перемещаются в отдельную коллекцию, чтобы их было проще найти',
    'Trait':
        'Признак',
    'The trait to look for in materials, in order to isolate their assigned faces into a separate object':
        'Признак, который ищется в материалах, чтобы выделить назначенные им грани в отдельный объект',
    'Transparent':
        'С прозрачностью',
    "Material uses alpha transparency, via Transparent BSDF or Principled BSDF's alpha slot.":
        'Материал использует альфа-прозрачность через прозрачный BSDF или вход альфы принципиального BSDF.',
    'Emissive':
        'С излучением',
    "Material uses Emission shader or Principled BSDF's Emission slot":
        'Материал использует шейдер излучения или вход излучения принципиального BSDF',
    'Animated':
        'С анимацией',
    'Material uses an Image Sequence node, or contains animation data from keyframes and/or drivers':
        'Материал использует ноду секвенции изображений или содержит данные анимации из ключевых кадров и/или драйверов',
    '{names} and {count} more':
        '{names} и ещё {count}',
    'Created bake target in {count} material(s).':
        'Цель запекания создана в материалах: {count}.',
    'Deleted {count} bake target node(s).':
        'Удалено нод цели запекания: {count}.',
    'Created and assigned {count} UV Map node(s).':
        'Создано и назначено нод UV-карты: {count}.',
    'Renamed the UV map layer for {count} object(s).':
        'Слой UV-карты переименован в объектах: {count}.',
    'Set the active UV slot for {count} object(s).':
        'Активный UV-слот задан в объектах: {count}.',
    'Assigned vertex color layer in {count} material(s).':
        'Слой цвета вершин назначен в материалах: {count}.',
    'Renamed vertex color slot in {count} object(s).':
        'Слот цвета вершин переименован в объектах: {count}.',
    'Converted color attribute slot in {count} object(s).':
        'Слот атрибута цвета преобразован в объектах: {count}.',
    'Updated alpha settings for {count} material(s).':
        'Настройки альфы обновлены в материалах: {count}.',
    'Applied unified node settings in {count} material(s).':
        'Унифицированные настройки нод применены в материалах: {count}.',
    'Switched shader in {count} material(s).':
        'Шейдер сменён в материалах: {count}.',
    'Applied template to {count} material(s).':
        'Шаблон применён к материалам: {count}.',
    'Renamed {count} material(s).':
        'Переименовано материалов: {count}.',
    'Isolated {count} material(s) with the trait "{trait}" into {objects} separate object(s).':
        'Материалы с признаком «{trait}» ({count}) изолированы в отдельные объекты ({objects}).',
    'Updated backface culling settings in {count} material(s).':
        'Настройки скрытия задних граней обновлены в материалах: {count}.',
    'Audited {count} material(s) on {objects} object(s).':
        'Проверено материалов: {count}, объектов: {objects}.',
    'Material Audit':
        'Проверка материалов',
    'Hooked up textures in {count} of {total} material(s).':
        'Текстуры подключены в {count} из {total} материалов.',
    'Merged {count} duplicate material(s) into {kept} material(s).':
        'Дубликаты материалов ({count}) объединены в материалы ({kept}).',
    'Node Unify':
        'Унификация нод',
    'Bake Target Node':
        'Нода цели запекания',
    'Material Templates':
        'Шаблоны материалов',
    'Texture Sets':
        'Наборы текстур',
    'Transparency':
        'Прозрачность',
    'Backface Culling':
        'Не отображать задние грани',
    'Vertex Colors':
        'Цвета вершин',
    'Has no nodes':
        'Нет нод',
    'Has no Material Output node':
        'Нет ноды вывода материала',
    'Select a mesh object that has a material with nodes first':
        'Сначала выделите меш-объект, у которого есть материал с нодами',
    'There is no active Image Texture node with an image loaded. Click on an Image Texture node to set it as active first':
        'Нет активной ноды текстуры изображения с загруженным изображением. Сначала щёлкните по ноде текстуры изображения, чтобы сделать её активной',
    'Copied "{image}" as the Bake Target.':
        '«{image}» скопировано как цель запекания.',
    'There is no currently set Bake Target. Use the Copy button first to set one.':
        'Цель запекания не задана. Сначала задайте её кнопкой «Копировать».',
    'The previously copied Bake Target image texture can no longer be found.':
        'Ранее скопированная текстура цели запекания больше не найдена.',
    'There is no active node. Click on a node to set one as active':
        'Нет активной ноды. Щёлкните по ноде, чтобы сделать её активной',
    'Set "{node}" as the template node.':
        '«{node}» задана как нода-шаблон.',
    "You haven't set a template yet. Use the Set as Template button to set one.":
        'Вы ещё не задали шаблон. Задайте его кнопкой «Сделать нодой-шаблоном».',
    "The template node's parent material no longer exists. Use the Set as Template button to set a new one":
        'Материал, содержавший ноду-шаблон, больше не существует. Задайте новый шаблон кнопкой «Сделать нодой-шаблоном»',
    'The template node no longer exists. Use the Set as Template button to set a new one':
        'Нода-шаблон больше не существует. Задайте новую кнопкой «Сделать нодой-шаблоном»',
    'The active face has no material with nodes assigned to it.':
        'Активной грани не назначен материал с нодами.',
    'No texture was found. Make sure the active object has at least 1 material, with at least 1 texture assigned to it. Then go into Edit mode and select a face, then try running the operation again':
        'Текстура не найдена. Убедитесь, что у активного объекта есть хотя бы 1 материал с хотя бы 1 назначенной текстурой. Затем перейдите в режим редактирования, выделите грань и повторите операцию',
    'Copied texture "{image}".':
        'Текстура «{image}» скопирована.',
    'No texture has been copied yet. Use Copy Active Face Texture first.':
        'Текстура ещё не скопирована. Сначала используйте «Копировать текстуру активной грани».',
    'The copied texture "{image}" can no longer be found.':
        'Скопированная текстура «{image}» больше не найдена.',
    'No image texture node was found. Make sure the active object has at least 1 material, with at least 1 image texture node in its node tree.':
        'Нода текстуры изображения не найдена. Убедитесь, что у активного объекта есть хотя бы 1 материал с хотя бы 1 нодой текстуры изображения в дереве нод.',
    'No diffuse textures were found in the selected materials':
        'В выбранных материалах не найдено диффузных текстур',
    'No textures found.':
        'Текстуры не найдены.',
    'No duplicates found among {count} material(s).':
        'Среди материалов ({count}) дубликатов не найдено.',
    'Nothing is connected to the Material Output node':
        'К ноде вывода материала ничего не подключено',
    'Select at least one mesh object first':
        'Сначала выделите хотя бы один меш-объект',
    "{count} object(s) skipped - slot {slot} doesn't exist.":
        'Пропущено объектов: {count} — слота {slot} не существует.',
    "Use 'Create Vertex Color Layer(s)' to add missing slots first.":
        'Сначала добавьте недостающие слоты кнопкой «Создать слой(и) цвета вершин».',
    'Data type: {type} / Domain: {domain}':
        'Тип данных: {type} / Домен: {domain}',
    '{count} object(s) already matched the chosen combination.':
        'Объектов, уже соответствовавших выбранному сочетанию: {count}.',
    "No custom template has been set yet. Use the 'Set Active Material as Template' button, or pick a material in the Custom Template field":
        'Пользовательский шаблон ещё не задан. Используйте кнопку «Сделать активный материал шаблоном» или выберите материал в поле «Пользовательский шаблон»',
    'The custom template material "{material}" has no nodes.':
        'У материала пользовательского шаблона «{material}» нет нод.',
    'The only selected material is the custom template itself. Select objects with other materials to apply it to':
        'Единственный выбранный материал — сам пользовательский шаблон. Выделите объекты с другими материалами, к которым его нужно применить',
    'Set "{material}" as the custom template. Albedo texture slot: node "{node}".':
        '«{material}» задан как пользовательский шаблон. Слот текстуры альбедо: нода «{node}».',
    'Set "{material}" as the custom template. It has no Image Texture node, so no albedo textures will be kept.':
        '«{material}» задан как пользовательский шаблон. В нём нет ноды текстуры изображения, поэтому текстуры альбедо сохраняться не будут.',
    'Replaced {count} duplicate material(s).':
        'Заменено дубликатов материалов: {count}.',
    'Selected trait has already been fully isolated in the selected object(s).':
        'Выбранный признак уже полностью изолирован в выделенных объектах.',
    'There are no textures in this Blender file':
        'В этом файле Blender нет текстур',
    'Removed {count} duplicate texture(s).':
        'Удалено дубликатов текстур: {count}.',
    '{material}  (used by: {objects})':
        '{material}  (используется в: {objects})',
    'Object "{object}" has {count} empty material slot(s)':
        'У объекта «{object}» пустых слотов материалов: {count}',
    'Object(s) with no materials at all: {objects}':
        'Объекты совсем без материалов: {objects}',
    'No problems found.':
        'Проблем не найдено.',
    'Found {count} problem(s), {materials} material(s) affected.':
        'Найдено проблем: {count}, затронуто материалов: {materials}.',
    'Full report: Text Editor > "{name}"':
        'Полный отчёт: Текстовый редактор > «{name}»',
    'Nothing new to connect: the textures are already hooked up, no matching textures were found next to the albedo textures, or there is no Principled BSDF.':
        'Нечего подключать: текстуры уже подключены, рядом с текстурами альбедо не найдено подходящих текстур, или нет принципиального BSDF.',
    'Collapsed {count} duplicate material slot(s) on {meshes} mesh(es).':
        'Сведено дублирующихся слотов материалов: {count}, в мешах: {meshes}.',
    '... and {count} more.':
        '… и ещё {count}.',
    'Image Texture node "{node}" has no image':
        'У ноды текстуры изображения «{node}» нет изображения',
    'Created {count} vertex color layer(s) across {objects} object(s).':
        'Создано слоёв цвета вершин: {count}, в объектах: {objects}.',
    'Kept the albedo texture in {count} of them.':
        'Текстура альбедо сохранена в {count} из них.',
    'Renamed {count} texture(s).':
        'Переименовано текстур: {count}.',
    '... and {count} more line(s).':
        '… и ещё строк: {count}.',
    'Image "{image}" can\'t be found at: {path}':
        'Изображение «{image}» не найдено по пути: {path}',
    'UV map "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'UV-карты «{name}» (нода «{node}») нет у: {objects}',
    'Applied custom template "{material}" to {count} material(s).':
        'Пользовательский шаблон «{material}» применён к материалам: {count}.',
    'Saved Node:':
        'Сохранённая нода:',
    'Color attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'Атрибута цвета «{name}» (нода «{node}») нет у: {objects}',
    'Attribute "{name}" (node "{node}") doesn\'t exist on: {objects}':
        'Атрибута «{name}» (нода «{node}») нет у: {objects}',
}
