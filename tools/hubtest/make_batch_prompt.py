#!/usr/bin/env python3
"""Layer 3: writes batch-prompt.md - paste it ONCE into a new chat in the Hub Project; the Hub answers all questions in the '### ID' format that grade.py reads.
Usage: python3 make_batch_prompt.py [--only star]"""
import yaml, sys
only = "--only" in sys.argv and "star" in sys.argv
T = [t for t in yaml.safe_load(open("tests.yaml", encoding="utf-8")) if t["priority"] or not only]
out = ["Vou fazer uma bateria de testes ao Hub. Responde a cada pergunta como responderias normalmente (mesmas regras, mesmas fontes, cita a pasta de cada fonte), mas sem conversa entre perguntas.",
       "Para cada pergunta usa EXATAMENTE este formato: uma linha `### ID` (por exemplo `### A1`) e depois a resposta. Não resumas, não saltes perguntas, não juntes respostas. Se não conseguires responder, escreve isso na resposta.",
       "Responde a cada pergunta de forma independente, como se fosse um chat novo.", ""]
for t in T: out.append(f"### {t['id']}\n{t['question']}\n")
open("batch-prompt.md", "w", encoding="utf-8").write("\n".join(out)); print(len(T), "questions written to batch-prompt.md")
