"""مولّد تلقائياً — مكتبة plantuml_mcp_server لـ APL.

مكتبة plantuml_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plantuml_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLANTUML_MCP_SERVER_FUNCS = {
    "مكتبة_بلانتومل_مكب_سيرفير_بلانتومل_ديكود": "plantuml_mcp_server.plantuml_mcp_server.plantuml_decode",
    "مكتبة_بلانتومل_مكب_سيرفير_بلانتومل_ينكود": "plantuml_mcp_server.plantuml_mcp_server.plantuml_encode",
    "مكتبة_بلانتومل_مكب_سيرفير_جينيرات_بلانتومل_يماج": "plantuml_mcp_server.plantuml_mcp_server.generate_plantuml_image",
    "مكتبة_بلانتومل_مكب_سيرفير_جينيرات_دياجرام": "plantuml_mcp_server.plantuml_mcp_server.generate_diagram",
    "مكتبة_بلانتومل_مكب_سيرفير_فاليدات_بلانتومل_سينتاكس": "plantuml_mcp_server.plantuml_mcp_server.validate_plantuml_syntax",
    "مكتبة_بلانتومل_مكب_سيرفير_مين": "plantuml_mcp_server.plantuml_mcp_server.main",
}

PLANTUML_MCP_SERVER_CONSTS = {
    "مكتبة_بلانتومل_مكب_سيرفير_بلانتومل_سيرفير": "plantuml_mcp_server.plantuml_mcp_server.PLANTUML_SERVER",
}

IMPORT_MODULES = ['plantuml_mcp_server', 'plantuml_mcp_server.plantuml_mcp_server']
IMPORT_CHECK = r"(?<![\w.])(?:plantuml_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLANTUML_MCP_SERVER_HELP = [
    "# plantuml_mcp_server - مكتبة plantuml_mcp_server للغة APL",
]

_PLANTUML_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plantuml_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLANTUML_MCP_SERVER_CONSTS:
        return PLANTUML_MCP_SERVER_CONSTS[word]
    if word in PLANTUML_MCP_SERVER_FUNCS:
        return PLANTUML_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLANTUML_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLANTUML_MCP_SERVER_TOKEN.sub(_plantuml_mcp_server_replace, text)
