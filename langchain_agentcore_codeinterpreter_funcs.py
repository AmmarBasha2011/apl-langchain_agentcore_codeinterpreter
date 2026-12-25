"""مولّد تلقائياً — مكتبة langchain_agentcore_codeinterpreter لـ APL.

مكتبة langchain_agentcore_codeinterpreter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_agentcore_codeinterpreter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_AGENTCORE_CODEINTERPRETER_FUNCS = {
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_أغلق": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.close",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_إنشاء": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.create",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اجريب": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.agrep",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اجلوب": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.aglob",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_احذف": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.delete",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_ادونلود_فيليس": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.adownload_files",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اديليت": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.adelete",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اريد": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.aread",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اقرأ": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.read",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اكتب": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.write",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_الس": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.als",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اوبلود_فيليس": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.aupload_files",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_اوريت": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.awrite",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_ايديت": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.aedit",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_ايكسيكوت": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.aexecute",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_جريب": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.grep",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_جلوب": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.glob",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_دونلود_فيليس": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.download_files",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_لس": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.ls",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_وبلود_فيليس": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.upload_files",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_يديت": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.edit",
    "مكتبة_ساندبوكس_اجينت_كور_ساندبوكس_يكسيكوت": "langchain_agentcore_codeinterpreter.sandbox.AgentCoreSandbox.execute",
    "مكتبة_ساندبوكس_سيسيون_منتهي_خطأ": "langchain_agentcore_codeinterpreter.sandbox.SessionExpiredError",
}

LANGCHAIN_AGENTCORE_CODEINTERPRETER_CONSTS = {
    "مكتبة_ساندبوكس_TYPE_تشيكينج": "langchain_agentcore_codeinterpreter.sandbox.TYPE_CHECKING",
    "مكتبة_ساندبوكس_افتراضي_يكسيكوت_مهلة": "langchain_agentcore_codeinterpreter.sandbox.DEFAULT_EXECUTE_TIMEOUT",
    "مكتبة_ساندبوكس_ينتيجراتيون_ساورك": "langchain_agentcore_codeinterpreter.sandbox.INTEGRATION_SOURCE",
}

IMPORT_MODULES = ['langchain_agentcore_codeinterpreter', 'langchain_agentcore_codeinterpreter.sandbox']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_agentcore_codeinterpreter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_AGENTCORE_CODEINTERPRETER_HELP = [
    "# langchain_agentcore_codeinterpreter - مكتبة langchain_agentcore_codeinterpreter للغة APL",
]

_LANGCHAIN_AGENTCORE_CODEINTERPRETER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_agentcore_codeinterpreter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_AGENTCORE_CODEINTERPRETER_CONSTS:
        return LANGCHAIN_AGENTCORE_CODEINTERPRETER_CONSTS[word]
    if word in LANGCHAIN_AGENTCORE_CODEINTERPRETER_FUNCS:
        return LANGCHAIN_AGENTCORE_CODEINTERPRETER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_AGENTCORE_CODEINTERPRETER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_AGENTCORE_CODEINTERPRETER_TOKEN.sub(_langchain_agentcore_codeinterpreter_replace, text)
