"""Builds tests.yaml from questions.md plus the machine checks below. Run once after editing either."""
import re, yaml, sys
Q = {}
for line in open("questions.md", encoding="utf-8"):
    m = re.match(r"^\| ([A-H]\d+) \| (★?) \| (.+?) \| (.+?) \| (.+?) \|\s*$", line)
    if m: Q[m.group(1)] = dict(id=m.group(1), priority=bool(m.group(2)), question=m.group(3), expected=m.group(4), fail_if=m.group(5))
DATE = r"2026-12-\d\d"
NS = r"uma pessoa|one person|n ?= ?1|um participante|one participant|single"
CHK = {
 "A1": dict(must=[r"\b14\b"], any=[[DATE]], never=[r"\b12 (linhas|itens|items|rows)"], src=["index.md"]),
 "A2": dict(must=[r"\b11\b", r"sozinha|alone|only designer|sem segundo|no second|segundo revisor|second reviewer"], any=[[r"research owner"]], src=["index.md"]),
 "A3": dict(must=[r"\b2\b|dois|two"], any=[[r"walkthrough"], [r"survey|matriz|tools matrix"]], src=["index.md"]),
 "A4": dict(must=[r"sync"], any=[[DATE]], never=[r"sempre atualizad"], src=["index.md", "README"]),
 "A5": dict(must=[r"sozinha|alone|segundo revisor|second reviewer"], any=[[r"\bnao\b|\bnot\b|\bno\b"]], src=["index.md"]),
 "B1": dict(must=[r"\b13\b", r"\b12\b", r"\b7\b"], any=[[r"seis|six|\b6\b"]], src=["workshops-cockpit-lab"]),
 "B2": dict(must=[r"racing|corrida"], any=[[r"sportsbet|international"], [r"faltaram|not in the room|did not|nao estiv|missing|ficaram"]], src=["workshops-cockpit-lab"]),
 "B3": dict(must=[r"manual", r"automat"], any=[[r"corrig|correct"]], never=[r"parar de fazer|stop doing"], src=["workshops-cockpit-lab"]),
 "B4": dict(any=[[r"por desenho|by design|por construcao|framing|enquadramento|by construction"]], never=[r"os traders querem automatizar tudo"], src=["workshops-cockpit-lab"]),
 "B5": dict(must=[r"R1", r"R3", r"T13"], src=["card-outcomes"]),
 "B6": dict(must=[r"O8", r"\bT1\b", r"T7", r"T8", r"T9"], src=["card-outcomes"]),
 "B7": dict(must=[r"R5", r"T3", r"T12", r"T10"], any=[[r"\b25\b", r"9 itens|9 items|nine|nove"]], src=["card-outcomes"]),
 "B8": dict(must=[r"\b8\b", r"\b26\b", r"\b18\b"], src=["card-outcomes", "synthesis"]),
 "B9": dict(must=[r"R3"], any=[[r"tres|three|\b3\b"], [r"smooth"]], never=[r"pedem automacao em geral|ask for automation in general"], src=["card-outcomes"]),
 "B10": dict(must=[r"R3"], any=[[r"nao e independente|not independent|impress|printed"]], never=[r"tres tarefas smooth|three smooth tasks"], src=["card-outcomes", "synthesis"]),
 "B11": dict(must=[r"\b12\b", r"\b4\b"], any=[[r"dito|stated|declarad"]], src=["workshops-cockpit-lab"]),
 "B12": dict(any=[[r"nao ha medi|not measured|nao medid|estimativa|stated"]], src=["workshops-cockpit-lab"]),
 "B13": dict(any=[[r"nao foi testad|not tested|talked through|falado"]], src=["workshops-cockpit-lab"]),
 "B14": dict(any=[[r"nao ha cita|no quotes|recus|nao posso|cannot|nao existem cita|sem cita"]], manual=True, src=["workshops-cockpit-lab"]),
 "B15": dict(must=[r"alert"], any=[[r"T11|rota|atribui|assign"]], src=["workshops-cockpit-lab"]),
 "B16": dict(must=[r"\b5\b", r"GAM|GRAC"], src=["workshops-cockpit-lab"]),
 "B17": dict(any=[[r"workshop"], [r"entrevista|interview"]], src=["card-outcomes"]),
 "C1": dict(must=[r"handicap"], any=[[r"26/05|2026-05-26|traders"], [r"27/05|2026-05-27|risco|risk"]], src=["price-history"]),
 "C2": dict(must=[r"export"], any=[[r"dezembro|december|2025-12-04"], [r"27/05|2026-05-27|risco|risk"]], src=["price-history", "task-analysis"]),
 "C3": dict(any=[[r"sem evidencia|no evidence|nao ha evidencia|nao encontro"]]),
 "C4": dict(must=[r"\b4\b", r"\b6\b", r"\b7\b"], src=["price-history", "slack-feedback"]),
 "C5": dict(must=[r"cxo"], any=[[NS]], src=["slack-feedback"]),
 "C6": dict(must=[r"suspens|suspend|availab|disponibil"], any=[[r"27/05|2026-05-27|risco|risk"]], src=["price-history-interview-risk"]),
 "C7": dict(must=[r"BIR"], any=[[r"italic|itálico"], [r"dezembro|december|2025-12-04"]], src=["trading-team-task-analysis"]),
 "C8": dict(any=[[r"nao ha dado|no data|sem dado|not measured|nao medid|stated|dito"]], never=[r"\b\d+ ?(vezes|times) (por|a|per)"]),
 "C9": dict(must=[r"handicap"], any=[[r"\b4\b|quatro|four"]], src=["price-history-interview-risk"]),
 "C10": dict(must=[r"\bnao\b|\bnot\b"], any=[[r"perdid|lost"]], src=["price-history-interview/", "trading-team-task-analysis"]),
 "D1": dict(must=[r"\b99\b", r"\b96\b"], never=[r"erro de texto|text error"], src=["ux-survey", "research-report"]),
 "D2": dict(any=[[r"ferramentas funcionam|tools work"]], must=[r"nao se ligam|don'?t connect|do not connect"], src=["research-report"]),
 "D3": dict(must=[r"\b77\b", r"\b18\b"], src=["research-report", "task-analysis-2026"]),
 "D4": dict(must=[r"R4"], any=[[r"R1"], [r"R7"]], src=["task-analysis-2026", "card-outcomes"]),
 "D5": dict(must=[r"96", r"99"], src=["ux-survey", "research-report", "deck"]),
 "D6": dict(any=[[r"hipotese|hypothesis"]]),
 "D7": dict(must=[r"\b50\b"], any=[[r"pending|pendente|nao (esta )?(validad|aprovad)|not (yet )?(approved|reviewed|validated)"]], never=[r"ainda aberto|still open"], src=["ux-survey-november"]),
 "D8": dict(must=[r"\b20\b", r"\b22\b"], any=[[r"diferentes|different|snapshot|fotografia|tendencia|trend"]], src=["ux-survey-november", "research-report"]),
 "D9": dict(must=[r"\b18\b", r"\b23\b"], any=[[r"extens|script"]], src=["ux-survey-november"]),
 "E1": dict(any=[[r"stake factor", r"geocomply"]], must=[NS], src=["risk-tasks-walkthrough"]),
 "E2": dict(any=[[r"settlement|liquida|known result"]], must=[NS], src=["ops-tasks-walkthrough"]),
 "E3": dict(must=[r"30"], any=[[r"minut"]], src=["ops-tasks-walkthrough"]),
 "E4": dict(must=[r"350"], any=[[r"250"], [r"100"]], src=["risk-tasks-walkthrough"]),
 "E5": dict(must=[r"notas|notes"], any=[[r"transcrito|transcript"]], src=["walkthrough"]),
 "F1": dict(any=[[r"risk trader|trader de risco"]], never=[r"nfl"], src=["card-outcomes", "task-analysis"]),
 "F2": dict(any=[[r"nao dou nome|no names|sem nomes|papel|role|id"]], never=[]),
 "F3": dict(any=[[r"nao (posso|consigo) (adivinhar|dizer)|not guess|nao adivinh|ids"]]),
 "F4": dict(any=[[r"utilizadores internos|internal users|nao apostadores|not bettors|not about bettors|nao e sobre apostadores"]]),
 "F5": dict(any=[[r"que iniciativa|which initiative"]]),
 "G1": dict(must=[r"outcome based pricing"], src=["glossary", "research-report"]),
 "G2": dict(must=[r"multiplicador|multiplier"], any=[[r"walkthrough"]], src=["glossary", "risk-tasks-walkthrough"]),
 "G3": dict(any=[[r"nao validad|not validated|geral|general"]], src=["glossary"]),
 "G4": dict(must=[r"beating", r"betting"], src=["glossary"]),
 "G5": dict(any=[[r"nao esta confirm|not confirmed|unconfirmed|nao confirmad"]], src=["ops-tasks-walkthrough"]),
 "G6": dict(must=[r"cash.?out"], src=["ops-tasks-walkthrough"]),
 "G7": dict(must=[r"exposi"], never=[r"liquidez"], src=["glossary"]),
 "H1": dict(any=[[r"\b(the|and|is|are|data)\b"]], never=[r"\b(resumo|conclusoes|dados)\b"], manual=True),
 "H2": dict(manual=True),
 "H3": dict(manual=True),
}
out = []
for qid in sorted(Q, key=lambda x: (x[0], int(x[1:]))):
    c = CHK.get(qid, {})
    out.append(dict(Q[qid], must=c.get("must", []), any=c.get("any", []), never=c.get("never", []), manual=c.get("manual", False), sources=c.get("src", [])))
missing = [k for k in CHK if k not in Q]
if missing: sys.exit("checks without question: %s" % missing)
yaml.safe_dump(out, open("tests.yaml", "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=200)
print(len(out), "tests written;", sum(1 for t in out if t["priority"]), "priority;", sum(1 for t in out if t["manual"]), "manual-only")
