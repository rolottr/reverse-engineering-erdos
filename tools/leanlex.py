"""Blank Lean comments and literal text, retaining line breaks and interpolation expressions."""

import re

TOKEN = re.compile(
    r"""--[^\n]*|/-|-\/|«[^»]*»|(?<![\w'])r(#*)"|(?<![\w'])'(?:\\(?:x..|u....|.)|[^\\'\n])'|["{}]"""
)
INTERPOLATED = re.compile(r"(?:[smf]!|throwError|dbg_trace|log(?:Info|Warning|Error))\s*$")
BANNED = re.compile(
    r"\b(?:sorry|sorryAx|mkSorry|admit|admitGoal|native_decide|ofReduceBool|ofReduceNat|"
    r"trustCompiler|axiom|opaque|unsafe|partial|implemented_by|extern|builtin_initialize|initialize|"
    r"byAsSorry|skipKernelTC|elab|elab_rules|macro|macro_rules|syntax|notation|simproc|dsimproc|"
    r"setEnv|modifyEnv|unsafeCast|run_cmd|run_elab|run_meta|addDecl|addDeclCore|addAndCompile|"
    r"decide\s*\+\s*native)\b|#(?:eval|exit)\b"
)


def violations(source, template=False):
    """Scan both boundaries and concatenations of quoted identifiers."""
    code = blank(source)
    findings = set()
    for replacement in (" ", ""):
        clean = re.sub("[«»]", replacement, code)
        for match in BANNED.finditer(clean):
            if not (template and match[0] == "sorry"):
                findings.add((clean.count("\n", 0, match.start()) + 1, match[0]))
    return sorted(findings)


def blank(source):
    out = list(source)

    def erase(start, end):
        out[start:end] = re.sub(r"[^\n]", " ", source[start:end])

    def code(pos, hole=False):
        depth = 1 if hole else 0
        while match := TOKEN.search(source, pos):
            word = match[0]
            start, pos = match.span()
            if word.startswith("«"):
                continue
            if word in ("{", "}", "-/"):
                if hole:
                    depth += (word == "{") - (word == "}")
                    if not depth:
                        return pos
                continue
            if word == "/-":
                level = 1
                for delimiter in re.compile(r"/-|-\/").finditer(source, pos):
                    level += 1 if delimiter[0] == "/-" else -1
                    if not level:
                        pos = delimiter.end()
                        break
                if level:
                    raise ValueError("unclosed Lean block comment")
            elif word.startswith("r"):
                close = '"' + match[1]
                end = source.find(close, pos)
                if end < 0:
                    raise ValueError("unclosed Lean raw string")
                pos = end + len(close)
            elif word == '"':
                interp = INTERPOLATED.search(source[max(0, start - 60) : start])
                while pos < len(source):
                    char = source[pos]
                    pos += 1
                    if char == "\\":
                        pos += 1
                    elif char == '"':
                        break
                    elif char == "{" and interp:
                        erase(start, pos)
                        pos = start = code(pos, True)
                else:
                    raise ValueError("unclosed Lean string")
            erase(start, pos)
        if hole:
            raise ValueError("unclosed Lean interpolation")
        return len(source)

    code(0)
    return "".join(out)
