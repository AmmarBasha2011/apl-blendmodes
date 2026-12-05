"""مولّد تلقائياً — مكتبة blendmodes لـ APL.

مكتبة blendmodes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blendmodes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLENDMODES_FUNCS = {
    "بليندموديس_بليند_اديتيف": "blendmodes.blend.additive",
    "بليندموديس_بليند_الفا_كومب_شيل": "blendmodes.blend.alpha_comp_shell",
    "بليندموديس_بليند_بليند": "blendmodes.blend.blend",
    "بليندموديس_بليند_بليند_ليرس": "blendmodes.blend.blendLayers",
    "بليندموديس_بليند_بليند_ليرس_اري": "blendmodes.blend.blendLayersArray",
    "بليندموديس_بليند_بينليغت": "blendmodes.blend.pinlight",
    "بليندموديس_بليند_جرينميرج": "blendmodes.blend.grainmerge",
    "بليندموديس_بليند_جرينيكستراكت": "blendmodes.blend.grainextract",
    "بليندموديس_بليند_جلو": "blendmodes.blend.glow",
    "بليندموديس_بليند_داركين": "blendmodes.blend.darken",
    "بليندموديس_بليند_ديستاتوب": "blendmodes.blend.destatop",
    "بليندموديس_بليند_ديستاوت": "blendmodes.blend.destout",
    "بليندموديس_بليند_ديستين": "blendmodes.blend.destin",
    "بليندموديس_بليند_ديفيد": "blendmodes.blend.divide",
    "بليندموديس_بليند_ريفليكت": "blendmodes.blend.reflect",
    "بليندموديس_بليند_ساتوراتيون": "blendmodes.blend.saturation",
    "بليندموديس_بليند_سركاتوب": "blendmodes.blend.srcatop",
    "بليندموديس_بليند_سكرين": "blendmodes.blend.screen",
    "بليندموديس_بليند_سوفتليغت": "blendmodes.blend.softlight",
    "بليندموديس_بليند_فرق": "blendmodes.blend.difference",
    "بليندموديس_بليند_فيفيدليغت": "blendmodes.blend.vividlight",
    "بليندموديس_بليند_كسور": "blendmodes.blend.xor",
    "بليندموديس_بليند_كولاور": "blendmodes.blend.colour",
    "بليندموديس_بليند_كولاوربورن": "blendmodes.blend.colourburn",
    "بليندموديس_بليند_كولاوردودج": "blendmodes.blend.colourdodge",
    "بليندموديس_بليند_لومينوسيتي": "blendmodes.blend.luminosity",
    "بليندموديس_بليند_ليغتين": "blendmodes.blend.lighten",
    "بليندموديس_بليند_مولتيبلي": "blendmodes.blend.multiply",
    "بليندموديس_بليند_نورمال": "blendmodes.blend.normal",
    "بليندموديس_بليند_نيجاتيون": "blendmodes.blend.negation",
    "بليندموديس_بليند_هاردليغت": "blendmodes.blend.hardlight",
    "بليندموديس_بليند_هوي": "blendmodes.blend.hue",
    "بليندموديس_بليند_وفيرلي": "blendmodes.blend.overlay",
    "بليندموديس_بليند_يكسكلوسيون": "blendmodes.blend.exclusion",
    "بليندموديس_بليند_يماج_صحيح_إلى_عشري": "blendmodes.blend.imageIntToFloat",
    "بليندموديس_بليند_يماج_عشري_إلى_صحيح": "blendmodes.blend.imageFloatToInt",
    "بليندموديس_بليندتيب_بليند_نوع": "blendmodes.blendtype.BlendType",
}

BLENDMODES_CONSTS = {
    "بليندموديس_بليندتيب_بليند_نوع_GLOW": "blendmodes.blendtype.BlendType.GLOW",
    "بليندموديس_بليندتيب_بليند_نوع_HUE": "blendmodes.blendtype.BlendType.HUE",
    "بليندموديس_بليندتيب_بليند_نوع_XOR": "blendmodes.blendtype.BlendType.XOR",
    "بليندموديس_بليندتيب_بليند_نوع_اديتيف": "blendmodes.blendtype.BlendType.ADDITIVE",
    "بليندموديس_بليندتيب_بليند_نوع_بينليغت": "blendmodes.blendtype.BlendType.PINLIGHT",
    "بليندموديس_بليندتيب_بليند_نوع_جرينميرج": "blendmodes.blendtype.BlendType.GRAINMERGE",
    "بليندموديس_بليندتيب_بليند_نوع_جرينيكستراكت": "blendmodes.blendtype.BlendType.GRAINEXTRACT",
    "بليندموديس_بليندتيب_بليند_نوع_داركين": "blendmodes.blendtype.BlendType.DARKEN",
    "بليندموديس_بليندتيب_بليند_نوع_ديستاتوب": "blendmodes.blendtype.BlendType.DESTATOP",
    "بليندموديس_بليندتيب_بليند_نوع_ديستاوت": "blendmodes.blendtype.BlendType.DESTOUT",
    "بليندموديس_بليندتيب_بليند_نوع_ديستين": "blendmodes.blendtype.BlendType.DESTIN",
    "بليندموديس_بليندتيب_بليند_نوع_ديفيد": "blendmodes.blendtype.BlendType.DIVIDE",
    "بليندموديس_بليندتيب_بليند_نوع_ريفليكت": "blendmodes.blendtype.BlendType.REFLECT",
    "بليندموديس_بليندتيب_بليند_نوع_ساتوراتيون": "blendmodes.blendtype.BlendType.SATURATION",
    "بليندموديس_بليندتيب_بليند_نوع_سركاتوب": "blendmodes.blendtype.BlendType.SRCATOP",
    "بليندموديس_بليندتيب_بليند_نوع_سكرين": "blendmodes.blendtype.BlendType.SCREEN",
    "بليندموديس_بليندتيب_بليند_نوع_سوفتليغت": "blendmodes.blendtype.BlendType.SOFTLIGHT",
    "بليندموديس_بليندتيب_بليند_نوع_فرق": "blendmodes.blendtype.BlendType.DIFFERENCE",
    "بليندموديس_بليندتيب_بليند_نوع_فيفيدليغت": "blendmodes.blendtype.BlendType.VIVIDLIGHT",
    "بليندموديس_بليندتيب_بليند_نوع_كولاور": "blendmodes.blendtype.BlendType.COLOUR",
    "بليندموديس_بليندتيب_بليند_نوع_كولاوربورن": "blendmodes.blendtype.BlendType.COLOURBURN",
    "بليندموديس_بليندتيب_بليند_نوع_كولاوردودج": "blendmodes.blendtype.BlendType.COLOURDODGE",
    "بليندموديس_بليندتيب_بليند_نوع_لومينوسيتي": "blendmodes.blendtype.BlendType.LUMINOSITY",
    "بليندموديس_بليندتيب_بليند_نوع_ليغتين": "blendmodes.blendtype.BlendType.LIGHTEN",
    "بليندموديس_بليندتيب_بليند_نوع_مولتيبلي": "blendmodes.blendtype.BlendType.MULTIPLY",
    "بليندموديس_بليندتيب_بليند_نوع_نورمال": "blendmodes.blendtype.BlendType.NORMAL",
    "بليندموديس_بليندتيب_بليند_نوع_نيجاتيون": "blendmodes.blendtype.BlendType.NEGATION",
    "بليندموديس_بليندتيب_بليند_نوع_هاردليغت": "blendmodes.blendtype.BlendType.HARDLIGHT",
    "بليندموديس_بليندتيب_بليند_نوع_وفيرلي": "blendmodes.blendtype.BlendType.OVERLAY",
    "بليندموديس_بليندتيب_بليند_نوع_يكسكلوسيون": "blendmodes.blendtype.BlendType.EXCLUSION",
}

IMPORT_MODULES = ['blendmodes', 'blendmodes.blend', 'blendmodes.blendtype']
IMPORT_CHECK = r"(?<![\w.])(?:blendmodes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLENDMODES_HELP = [
    "# blendmodes - مكتبة blendmodes للغة APL",
]

_BLENDMODES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blendmodes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLENDMODES_CONSTS:
        return BLENDMODES_CONSTS[word]
    if word in BLENDMODES_FUNCS:
        return BLENDMODES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLENDMODES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLENDMODES_TOKEN.sub(_blendmodes_replace, text)
