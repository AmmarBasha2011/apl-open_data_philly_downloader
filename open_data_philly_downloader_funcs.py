"""مولّد تلقائياً — مكتبة open_data_philly_downloader لـ APL.

مكتبة odp_downloader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية odp_downloader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPEN_DATA_PHILLY_DOWNLOADER_FUNCS = {
    "ودب_دونلودير_اوتبوت_CSV_اوتبوت": "odp_downloader.output.CSVOutput",
    "ودب_دونلودير_اوتبوت_CSV_اوتبوت_أغلق": "odp_downloader.output.CSVOutput.close",
    "ودب_دونلودير_اوتبوت_CSV_اوتبوت_اكتب": "odp_downloader.output.CSVOutput.write",
    "ودب_دونلودير_اوتبوت_SQ_ليت_اوتبوت": "odp_downloader.output.SQLiteOutput",
    "ودب_دونلودير_اوتبوت_SQ_ليت_اوتبوت_أضف_ينديكسيس": "odp_downloader.output.SQLiteOutput.add_indexes",
    "ودب_دونلودير_اوتبوت_SQ_ليت_اوتبوت_أغلق": "odp_downloader.output.SQLiteOutput.close",
    "ودب_دونلودير_اوتبوت_SQ_ليت_اوتبوت_اكتب": "odp_downloader.output.SQLiteOutput.write",
    "ودب_دونلودير_اوتبوت_SQ_ليت_اوتبوت_ريسيت": "odp_downloader.output.SQLiteOutput.reset",
    "ودب_دونلودير_اوتبوت_نورماليز": "odp_downloader.output.normalize",
    "ودب_دونلودير_دونلود_دونلودير": "odp_downloader.download.Downloader",
    "ودب_دونلودير_دونلود_دونلودير_دونلود": "odp_downloader.download.Downloader.download",
    "ودب_دونلودير_دونلود_دونلودير_دونلود_حسب_تاريخ_ووقت": "odp_downloader.download.Downloader.download_by_datetime",
    "ودب_دونلودير_دونلود_دونلودير_دونلود_حسب_كولومن": "odp_downloader.download.Downloader.download_by_column",
    "ودب_دونلودير_دونلود_دونلودير_فيلدس": "odp_downloader.download.Downloader.fields",
    "ودب_دونلودير_سقل_سقليت_نوع": "odp_downloader.sql.sqlite_type",
    "ودب_دونلودير_سقل_ليتيرال": "odp_downloader.sql.literal",
    "ودب_دونلودير_سقل_يدينتيفير": "odp_downloader.sql.identifier",
    "ودب_دونلودير_كلي_كومون_خيارات": "odp_downloader.cli.common_options",
    "ودب_دونلودير_كلي_ماك_دونلودير": "odp_downloader.cli.make_downloader",
    "ودب_دونلودير_كلينت_كارتو_خطأ": "odp_downloader.client.CartoError",
    "ودب_دونلودير_كلينت_كارتو_كلينت": "odp_downloader.client.CartoClient",
    "ودب_دونلودير_كلينت_كارتو_كلينت_تكرار_كويري": "odp_downloader.client.CartoClient.iter_query",
    "ودب_دونلودير_كلينت_كارتو_كلينت_كويري": "odp_downloader.client.CartoClient.query",
}

OPEN_DATA_PHILLY_DOWNLOADER_CONSTS = {
    "ودب_دونلودير_كلينت_CARTO_SQL_URL": "odp_downloader.client.CARTO_SQL_URL",
}

IMPORT_MODULES = ['odp_downloader', 'odp_downloader.cli', 'odp_downloader.client', 'odp_downloader.download', 'odp_downloader.output', 'odp_downloader.sql']
IMPORT_CHECK = r"(?<![\w.])(?:odp_downloader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPEN_DATA_PHILLY_DOWNLOADER_HELP = [
    "# open_data_philly_downloader - مكتبة odp_downloader للغة APL",
]

_OPEN_DATA_PHILLY_DOWNLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _open_data_philly_downloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPEN_DATA_PHILLY_DOWNLOADER_CONSTS:
        return OPEN_DATA_PHILLY_DOWNLOADER_CONSTS[word]
    if word in OPEN_DATA_PHILLY_DOWNLOADER_FUNCS:
        return OPEN_DATA_PHILLY_DOWNLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPEN_DATA_PHILLY_DOWNLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPEN_DATA_PHILLY_DOWNLOADER_TOKEN.sub(_open_data_philly_downloader_replace, text)
