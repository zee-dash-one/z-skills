#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Self-check for the pt-BR editorial scripts. Run: python3 test_scripts.py"""

import io
import json
import os
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from xml.dom import minidom

import build_review_docx as docx
import check_copyedit as ce
import check_tells as ct
import prose_stats as ps
import textutil as tu


def paras(text):
    return tu.paragraphs(text)


class TextUtil(unittest.TestCase):
    def test_joins_hyphenated_words_across_lines_and_pages(self):
        raw = "Na semana as vendas de papel higi\u2010\nênico subiram muito e o mes-\n=====PAGINA 2=====\nmo vale aqui.\n"
        ps_ = paras(raw)
        self.assertEqual(len(ps_), 1)
        self.assertIn("higiênico", ps_[0].text)
        self.assertIn("mesmo", ps_[0].text)

    def test_sentences_respect_abbreviations_and_footnotes(self):
        s = tu.sentences("O Sr. Silva chegou às 9h. Leu os registros.2 Depois saiu.")
        self.assertEqual(s, ["O Sr. Silva chegou às 9h.", "Leu os registros.", "Depois saiu."])


class ProseStats(unittest.TestCase):
    def test_syllables(self):
        cases = {"casa": 2, "saída": 3, "pão": 1, "muito": 2, "água": 2, "quente": 2,
                 "história": 4, "saúde": 3, "pais": 1, "país": 2, "coração": 3,
                 "ideia": 3, "quarta-feira": 4, "estatística": 5}
        for word, n in cases.items():
            self.assertEqual(ps.syllables(word), n, word)

    def test_flesch_ptbr_formula(self):
        # 10 words, 1 sentence, 20 syllables -> 248.835 - 10.15 - 169.2
        self.assertAlmostEqual(ps.flesch_ptbr(10, 1, 20), 69.485, places=3)
        self.assertEqual(ps.flesch_band(80), "muito fácil")
        self.assertEqual(ps.flesch_band(10), "muito difícil")

    def test_report_runs(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            ps.report("t", paras("A explicação que primeiro me ocorre é a que ocorreria a todos. Há sol. Há chuva. Há vento."))
        out = buf.getvalue()
        self.assertIn("ocorre", out)          # echo ocorre ... ocorreria
        self.assertIn("“Há…” x3", out)         # repeated opener


class Tells(unittest.TestCase):
    def levels(self, text):
        hits, _, _ = ct.scan(paras(text))
        return {k: [h[1] for h in v] for k, v in hits.items()}

    def test_strong_contrast_and_inflation(self):
        lv = self.levels("Isso não é ferramenta, é espelho. Foi um divisor de águas.")
        self.assertTrue(any(l.startswith("1") for l in lv["FORTE"]))
        self.assertTrue(any(l.startswith("4") for l in lv["FORTE"]))

    def test_dialogue_dash_and_curly_quotes_are_not_tells(self):
        lv = self.levels("— Vamos embora — disse ela.\n\nEle respondeu “não é agora, é depois”.")
        self.assertEqual(lv["FORTE"], [])
        self.assertEqual(lv["MÉDIO"], [])

    def test_narration_dash_is_medium(self):
        lv = self.levels("A casa estava cheia — e ninguém sabia o motivo.")
        self.assertIn("7 travessão como conector", lv["MÉDIO"])

    def test_portuguese_todo_is_not_a_placeholder(self):
        lv = self.levels("Todo mundo leu. O texto todo ficou bom. Ranges como 2019–2020 são corretos.")
        self.assertEqual(lv["RESÍDUO"], [])
        self.assertEqual(lv["MÉDIO"], [])
        self.assertTrue(self.levels("Falta revisar. TODO: fonte.")["RESÍDUO"])

    def test_chat_residue_fails(self):
        lv = self.levels("Aqui vai o texto. Espero que ajude!")
        self.assertTrue(lv["RESÍDUO"])


class Copyedit(unittest.TestCase):
    def groups(self, text):
        return [f[1] for f in ce.check_paragraphs(paras(text), fiction=False)]

    def test_catches_common_errors(self):
        samples = {
            "A idéia ficou clara.": "ortografia",
            "Saiu à partir das oito.": "crase",
            "Fazem dois anos que saiu.": "concordância",
            "Haviam muitos clientes.": "concordância",
            "Vou estar enviando amanhã.": "vícios",
            "Tenho certeza que vem.": "vícios",
            "Foi na reunião onde decidimos.": "pronomes",
            "Custou R$10,00 no total.": "números",
            "Andou 10km no total.": "números",
            "Ele chegou em casa cedo.": "regência",
        }
        for text, group in samples.items():
            self.assertIn(group, self.groups(text), text)

    def test_clean_sentences_pass(self):
        for text in ["Chegou na sexta, depois do pagamento.", "A ideia ficou clara às 9h.",
                     "Custou R$ 10,00 e andou 10 km.", "Faz dois anos que saiu."]:
            gs = [g for g in self.groups(text) if g != "referentes"]
            self.assertEqual(gs, [], text)

    def test_proof_checks(self):
        raw = ("linha um termina em hífen-\nlinha dois tam-\nbém termina em hí-\nfen e segue.\n"
               "Prova editorial · dezembro\nfim da página com pala-\n=====PAGINA 2=====\nvra partida.\n")
        out = [o[3] for o in ce.check_proof(raw, tu.page_filter(None))]
        self.assertTrue(any("cascata" in m for m in out))
        self.assertTrue(any("resíduo" in m for m in out))
        self.assertTrue(any("virada de página" in m for m in out))

    def test_term_consistency(self):
        res = ce.check_terms(paras("Levou um fardo e um pacote.\n\nO pacote rasgou."), ["fardo/pacote"])
        variants, counts, both = res[0]
        self.assertEqual((counts["fardo"], counts["pacote"], len(both)), (1, 2, 1))


class Docx(unittest.TestCase):
    def test_builds_valid_docx_with_tracked_changes_and_comments(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "cap.md")
            log = os.path.join(d, "log.json")
            out = os.path.join(d, "cap.docx")
            with open(src, "w", encoding="utf-8") as f:
                f.write("# Capítulo 1\n\nA segunda sabe a que horas fecham o portão.\n")
            with open(log, "w", encoding="utf-8") as f:
                json.dump({"edicoes": [
                    {"id": "1", "original": "fecham o portão", "sugestao": "fecha o portão",
                     "comentario": "Concordância."},
                    {"id": "2", "original": "A segunda", "comentario": "Quem é a segunda?"},
                    {"id": "3", "original": "não existe", "sugestao": "x"}]}, f)
            blocks = docx.load_blocks(src)
            with open(log, encoding="utf-8") as f:
                edits = json.load(f)["edicoes"]
            spans, misses = docx.locate(blocks, edits)
            document, comments = docx.build(blocks, spans, misses, "Teste", "2026-12-07T00:00:00Z")
            docx.write_docx(out, document, comments, "t", "2026-12-07T00:00:00Z")
            z = zipfile.ZipFile(out)
            for name in z.namelist():
                minidom.parseString(z.read(name))  # well-formed XML
            doc = z.read("word/document.xml").decode()
            self.assertEqual(doc.count("<w:ins "), 1)
            self.assertEqual(doc.count("<w:del "), 1)
            self.assertEqual(z.read("word/comments.xml").decode().count("<w:comment "), 2)
            self.assertEqual(len(misses), 1)
            self.assertIn("sem âncora", doc)


if __name__ == "__main__":
    unittest.main(verbosity=1)
