"""Translations of the Material Batch Tools interface, registered with Blender's own translation system.

Each language has its own module, named after Blender's language code, holding a TRANSLATIONS dictionary that maps
the add-on's English text to the translated text. Blender picks the language from Preferences > Interface >
Translation, and only translates the parts (interface, tooltips, reports) that are enabled there.

Adding text to the add-on: give it an entry in every language module, keeping any {placeholders} unchanged.
Arabic is edited in ar_EG.py, then make_arabic_display.py is run to regenerate ar_EG_display.py.
"""
import importlib

import bpy

# Blender language code -> module in this folder
LANGUAGES = {
    "de_DE": "de_DE",
    "fr_FR": "fr_FR",
    "es": "es",
    "pt_BR": "pt_BR",
    "pt_PT": "pt_PT",
    "ru_RU": "ru_RU",
    "ja_JP": "ja_JP",
    "zh_HANS": "zh_HANS",
    "zh_HANT": "zh_HANT",
    "hi_IN": "hi_IN",
    # Blender can't shape right-to-left text, so it gets the pre-shaped version
    "ar_EG": "ar_EG_display",
}

# Translation context for text where Blender's own translation of a common word doesn't fit the add-on
# (Blender's translations win over the add-on's in the default context)
ADDON_CONTEXT = "MatBatchTools"

# Blender looks up operator names in the "Operator" context, and everything else in the default context
CONTEXTS = (bpy.app.translations.contexts.default, bpy.app.translations.contexts.operator_default, ADDON_CONTEXT)


def build_translations():
    '''Returns the translations in the form bpy.app.translations.register() expects:
    {language: {(context, English text): translated text}}'''
    translations = {}
    for language, module_name in LANGUAGES.items():
        module = importlib.import_module(f".{module_name}", __name__)
        translations[language] = {(context, msgid): text
                                  for msgid, text in module.TRANSLATIONS.items() if text
                                  for context in CONTEXTS}
    return translations


def register(name):
    bpy.app.translations.register(name, build_translations())


def unregister(name):
    bpy.app.translations.unregister(name)
