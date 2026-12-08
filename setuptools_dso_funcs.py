"""مولّد تلقائياً — مكتبة setuptools_dso لـ APL.

مكتبة setuptools_dso للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setuptools_dso، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETUPTOOLS_DSO_FUNCS = {
    "سيتوبتولس_دسو_بروب_بروب_تولتشين": "setuptools_dso.probe.ProbeToolchain",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_تري_كومبيل": "setuptools_dso.probe.ProbeToolchain.try_compile",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_تشيك_تضمين": "setuptools_dso.probe.ProbeToolchain.check_include",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_تشيك_سيمبول": "setuptools_dso.probe.ProbeToolchain.check_symbol",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_تشيك_ميمبير": "setuptools_dso.probe.ProbeToolchain.check_member",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_تشيك_ينكلوديس": "setuptools_dso.probe.ProbeToolchain.check_includes",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_سيزيوف": "setuptools_dso.probe.ProbeToolchain.sizeof",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_كومبيل": "setuptools_dso.probe.ProbeToolchain.compile",
    "سيتوبتولس_دسو_بروب_بروب_تولتشين_يفال_ماكروس": "setuptools_dso.probe.ProbeToolchain.eval_macros",
    "سيتوبتولس_دسو_بروب_تولتشين_معلومات": "setuptools_dso.probe.ToolchainInfo",
    "سيتوبتولس_دسو_دسوكمد_DSO": "setuptools_dso.dsocmd.DSO",
    "سيتوبتولس_دسو_دسوكمد_بديست_وهيل": "setuptools_dso.dsocmd.bdist_wheel",
    "سيتوبتولس_دسو_دسوكمد_بديست_وهيل_جلب_تاج": "setuptools_dso.dsocmd.bdist_wheel.get_tag",
    "سيتوبتولس_دسو_دسوكمد_بديست_وهيل_فيناليز_خيارات": "setuptools_dso.dsocmd.bdist_wheel.finalize_options",
    "سيتوبتولس_دسو_دسوكمد_بديست_يج": "setuptools_dso.dsocmd.bdist_egg",
    "سيتوبتولس_دسو_دسوكمد_بديست_يج_شغّل_كوماند": "setuptools_dso.dsocmd.bdist_egg.run_command",
    "سيتوبتولس_دسو_دسوكمد_بويلد": "setuptools_dso.dsocmd.build",
    "سيتوبتولس_دسو_دسوكمد_بويلد_دسو": "setuptools_dso.dsocmd.build_dso",
    "سيتوبتولس_دسو_دسوكمد_بويلد_دسو_بويلد_دسو": "setuptools_dso.dsocmd.build_dso.build_dso",
    "سيتوبتولس_دسو_دسوكمد_بويلد_دسو_جين_معلومات_مودول": "setuptools_dso.dsocmd.build_dso.gen_info_module",
    "سيتوبتولس_دسو_دسوكمد_بويلد_دسو_شغّل": "setuptools_dso.dsocmd.build_dso.run",
    "سيتوبتولس_دسو_دسوكمد_بويلد_دسو_فيناليز_خيارات": "setuptools_dso.dsocmd.build_dso.finalize_options",
    "سيتوبتولس_دسو_دسوكمد_بويلد_دسو_ينيتياليز_خيارات": "setuptools_dso.dsocmd.build_dso.initialize_options",
    "سيتوبتولس_دسو_دسوكمد_بويلد_فيناليز_خيارات": "setuptools_dso.dsocmd.build.finalize_options",
    "سيتوبتولس_دسو_دسوكمد_بويلد_يكست": "setuptools_dso.dsocmd.build_ext",
    "سيتوبتولس_دسو_دسوكمد_بويلد_يكست_بويلد_يكستينسيون": "setuptools_dso.dsocmd.build_ext.build_extension",
    "سيتوبتولس_دسو_دسوكمد_بويلد_يكست_شغّل": "setuptools_dso.dsocmd.build_ext.run",
    "سيتوبتولس_دسو_دسوكمد_بويلد_يكست_فيناليز_خيارات": "setuptools_dso.dsocmd.build_ext.finalize_options",
    "سيتوبتولس_دسو_دسوكمد_دسو_2_ليبميكسين": "setuptools_dso.dsocmd.dso2libmixin",
    "سيتوبتولس_دسو_دسوكمد_دسو_2_ليبميكسين_دسو_2_ليب_بر": "setuptools_dso.dsocmd.dso2libmixin.dso2lib_pre",
    "سيتوبتولس_دسو_دسوكمد_دسو_2_ليبميكسين_دسو_2_ليب_بوست": "setuptools_dso.dsocmd.dso2libmixin.dso2lib_post",
    "سيتوبتولس_دسو_دسوكمد_سيستيم_كونكورينسي": "setuptools_dso.dsocmd.system_concurrency",
    "سيتوبتولس_دسو_دسوكمد_ماساج_دير_قائمة": "setuptools_dso.dsocmd.massage_dir_list",
    "سيتوبتولس_دسو_دسوكمد_يكسباند_ساورسيس": "setuptools_dso.dsocmd.expand_sources",
    "سيتوبتولس_دسو_دسوكمد_يكستينسيون": "setuptools_dso.dsocmd.Extension",
    "سيتوبتولس_دسو_دسوكمد_يملك_دسوس": "setuptools_dso.dsocmd.has_dsos",
    "سيتوبتولس_دسو_دسوكمد_ينستال": "setuptools_dso.dsocmd.install",
    "سيتوبتولس_دسو_دسوكمد_ينستال_فيناليز_خيارات": "setuptools_dso.dsocmd.install.finalize_options",
    "سيتوبتولس_دسو_رونتيم_أضف_دسو_ديريكتوري": "setuptools_dso.runtime.add_dso_directory",
    "سيتوبتولس_دسو_رونتيم_جد_دسو": "setuptools_dso.runtime.find_dso",
    "سيتوبتولس_دسو_رونتيم_جيتارجس": "setuptools_dso.runtime.getargs",
    "سيتوبتولس_دسو_رونتيم_ديلينك_بريبار_دسو": "setuptools_dso.runtime.dylink_prepare_dso",
    "سيتوبتولس_دسو_رونتيم_مين": "setuptools_dso.runtime.main",
    "سيتوبتولس_دسو_رونتيم_يمبورت_دسوينفو": "setuptools_dso.runtime.import_dsoinfo",
    "سيتوبتولس_دسو_سيتوب": "setuptools_dso.setup",
    "سيتوبتولس_دسو_سيثونيز": "setuptools_dso.cythonize",
    "سيتوبتولس_دسو_كومبيلير_جديد_كومبيلير": "setuptools_dso.compiler.new_compiler",
}

SETUPTOOLS_DSO_CONSTS = {
}

IMPORT_MODULES = ['setuptools_dso', 'setuptools_dso.compiler', 'setuptools_dso.dsocmd', 'setuptools_dso.probe', 'setuptools_dso.runtime']
IMPORT_CHECK = r"(?<![\w.])(?:setuptools_dso)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETUPTOOLS_DSO_HELP = [
    "# setuptools_dso - مكتبة setuptools_dso للغة APL",
]

_SETUPTOOLS_DSO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setuptools_dso_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETUPTOOLS_DSO_CONSTS:
        return SETUPTOOLS_DSO_CONSTS[word]
    if word in SETUPTOOLS_DSO_FUNCS:
        return SETUPTOOLS_DSO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETUPTOOLS_DSO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETUPTOOLS_DSO_TOKEN.sub(_setuptools_dso_replace, text)
