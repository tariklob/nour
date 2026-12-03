# Cours d'arabe : le verbe (conjugaison) et le petit mot (prépositions). Toutes les formes sont générées.
FA, KA, DA, SU, SH = "\u064e", "\u0650", "\u064f", "\u0652", "\u0651"
PRON = [("🧑", "هُوَ", "il"), ("🧑🧑", "هُمَا", "eux deux"), ("🧑🧑🧑", "هُمْ", "ils"), ("👧", "هِيَ", "elle"),
        ("👧👧", "هُمَا", "elles deux"), ("👧👧👧", "هُنَّ", "elles"), ("👉🧑", "أَنْتَ", "tu"),
        ("👉🧑👧", "أَنْتُمَا", "vous deux"), ("👉🧑🧑🧑", "أَنْتُمْ", "vous"), ("👉👧", "أَنْتِ", "tu (f)"),
        ("👉👧👧👧", "أَنْتُنَّ", "vous (f)"), ("🙂", "أَنَا", "je"), ("👨‍👩‍👧‍👦", "نَحْنُ", "nous")]
VERBS = [("ك", "ت", "ب", DA, "écrire"), ("ف", "ت", "ح", FA, "ouvrir"), ("د", "ر", "س", DA, "étudier")]

def past(a, b, c):
    s = a + FA + b + FA + c
    return [s + FA, s + FA + "ا", s + DA + "وا", s + FA + "ت" + SU, s + FA + "ت" + FA + "ا", s + SU + "ن" + FA,
            s + SU + "ت" + FA, s + SU + "ت" + DA + "م" + FA + "ا", s + SU + "ت" + DA + "م" + SU, s + SU + "ت" + KA,
            s + SU + "ت" + DA + "ن" + SH + FA, s + SU + "ت" + DA, s + SU + "ن" + FA + "ا"]

def present(a, b, c, v):
    core = a + SU + b + v + c
    pre = ["ي", "ي", "ي", "ت", "ت", "ي", "ت", "ت", "ت", "ت", "ت", "أ", "ن"]
    dual = FA + "ا" + "ن" + KA
    end = [DA, dual, DA + "و" + "ن" + FA, DA, dual, SU + "ن" + FA, DA, dual, DA + "و" + "ن" + FA,
           KA + "ي" + "ن" + FA, SU + "ن" + FA, DA, DA]
    return [p + FA + core + e for p, e in zip(pre, end)]

def imperative(a, b, c, v):
    core = "ا" + (DA if v == DA else KA) + a + SU + b + v + c
    ends = {6: SU, 7: FA + "ا", 8: DA + "وا", 9: KA + "ي", 10: SU + "ن" + FA}
    return [core + ends[i] if i in ends else None for i in range(13)]

def forms(v):
    a, b, c, vow, _ = v
    return {"Passé": past(a, b, c), "Présent": present(a, b, c, vow), "Impératif": imperative(a, b, c, vow)}

def rows(idx, answers, fr_extra=""):
    """Lignes d'exercice : 3 propositions, la bonne place tourne."""
    ids = [i for i, x in enumerate(answers) if x]
    out = []
    for k, i in enumerate(ids):
        wrong = [answers[j] for j in ids if answers[j] != answers[i]]
        d = [wrong[(k + 1) % len(wrong)], wrong[(k + 3) % len(wrong)]]
        if d[0] == d[1]: d[1] = wrong[(k + 2) % len(wrong)]
        ch = d[:]; ch.insert(k % 3, answers[i])
        out.append({"a": PRON[i][0], "b": PRON[i][1], "c": PRON[i][2] + fr_extra, "answer": answers[i], "choices": ch})
    return out

def table(head, trs):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in trs)
    return f'<div class="tw"><table class="tb"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def ar(x): return f'<span class="ar">{x}</span>'

def verbe():
    m = forms(VERBS[0])
    full = table(["Logo", "الضمير", "Traduction", "الماضي", "المضارع", "الأمر"],
                 [[PRON[i][0], ar(PRON[i][1]), PRON[i][2], ar(m["Passé"][i]), ar(m["Présent"][i]), ar(m["Impératif"][i] or "—")] for i in range(13)])
    pron = table(["Logo", "الضمير", "Traduction"], [[p[0], ar(p[1]), p[2]] for p in PRON])
    screens = [
        ("Le verbe dit une action", f"<p>Le <b>verbe</b> (الفِعْل) dit ce que quelqu’un fait : {ar('كَتَبَ')} <small>(il a écrit)</small>, {ar('فَتَحَ')} <small>(il a ouvert)</small>.</p><p>Il porte toujours une idée de <b>temps</b>. Tu vas apprendre à le conjuguer.</p>"),
        ("3 temps à connaître", f"<p>En arabe, un verbe se conjugue en trois formes :</p><ul><li><b>الماضي</b> : le passé, l’action est finie. {ar('كَتَبَ')}</li><li><b>المضارع</b> : le présent. {ar('يَكْتُبُ')}</li><li><b>الأمر</b> : l’ordre (impératif). {ar('اُكْتُبْ')}</li></ul>"),
        ("Les pronoms : qui fait l’action ?", "<p>Chaque personne a son pronom (الضمير). Retiens-les avec leurs petits logos :</p>" + pron),
        ("Le passé : on ajoute à la fin", f"<p>On part de {ar('كَتَبَ')} et on change <b>la fin</b> du verbe selon la personne : {ar('كَتَبْتُ')} (j’ai écrit), {ar('كَتَبُوا')} (ils ont écrit).</p><p>Astuce : <b>ـتُ</b> = je, <b>ـتَ</b> = tu, <b>ـنَا</b> = nous, <b>ـُوا</b> = ils.</p>"),
        ("Le présent : on ajoute au début et à la fin", f"<p>Au présent, une lettre est ajoutée au <b>début</b> : <b>ي</b> (il, ils), <b>ت</b> (elle, tu, vous), <b>أ</b> (je), <b>ن</b> (nous).</p><p>Exemples : {ar('يَكْتُبُ')} · {ar('تَكْتُبُ')} · {ar('أَكْتُبُ')} · {ar('نَكْتُبُ')}</p>"),
        ("L’impératif : seulement « tu » et « vous »", "<p>On donne un ordre seulement à la personne en face de soi : <b>tu</b>, <b>vous deux</b>, <b>vous</b>, <b>tu (f)</b>, <b>vous (f)</b>.</p><p>Pas d’impératif pour il, elle, je, nous.</p>"),
        ("Le tableau complet : le verbe « écrire »", "<p>Voici le modèle à retenir. Observe comment la fin change.</p>" + full)]
    ex = []
    for v in VERBS:
        for t, f in forms(v).items():
            ex.append({"group": f"{ar('')}".replace('<span class="ar"></span>', '') + v[0] + v[1] + v[2], "title": f"{t} : {v[4]}", "verb": f"{v[0]}{v[1]}{v[2]}", "rows": rows(0, f)})
    return {"kind": "verbe", "title": "Le verbe", "ar": "فِعْل", "color": "#0f6b57", "screens": screens, "ex": ex,
            "groups": [f"{v[0]}{v[1]}{v[2]}" for v in VERBS]}

SUFF = ["هِ", "هِمَا", "هِمْ", "هَا", "هِمَا", "هِنَّ", "كَ", "كِ", "كُمَا", "كُمْ", "كُنَّ", "ي", "نَا"]
def prep_forms(p):
    base = {"فِي": ["فِي" + s for s in ["هِ", "هِمَا", "هِمْ", "هَا", "هِمَا", "هِنَّ", "كَ", "كِ", "كُمَا", "كُمْ", "كُنَّ", "يَّ", "نَا"]],
            "مِنْ": ["مِنْ" + s for s in ["هُ", "هُمَا", "هُمْ", "هَا", "هُمَا", "هُنَّ", "كَ", "كِ", "كُمَا", "كُمْ", "كُنَّ"]] + ["مِنِّي", "مِنَّا"],
            "إِلَى": ["إِلَيْ" + s for s in ["هِ", "هِمَا", "هِمْ", "هَا", "هِمَا", "هِنَّ", "كَ", "كِ", "كُمَا", "كُمْ", "كُنَّ"]] + ["إِلَيَّ", "إِلَيْنَا"],
            "عَلَى": ["عَلَيْ" + s for s in ["هِ", "هِمَا", "هِمْ", "هَا", "هِمَا", "هِنَّ", "كَ", "كِ", "كُمَا", "كُمْ", "كُنَّ"]] + ["عَلَيَّ", "عَلَيْنَا"],
            "لِ": ["لَ" + s for s in ["هُ", "هُمَا", "هُمْ", "هَا", "هُمَا", "هُنَّ", "كَ", "كِ", "كُمَا", "كُمْ", "كُنَّ"]] + ["لِي", "لَنَا"]}
    return base[p]

PREPS = [("فِي", "dans, en", "فِي الْبَيْتِ", "dans la maison"), ("مِنْ", "de, depuis", "مِنَ الْمَسْجِدِ", "de la mosquée"),
         ("إِلَى", "vers, à", "إِلَى الْمَدْرَسَةِ", "vers l’école"), ("عَلَى", "sur", "عَلَى الطَّاوِلَةِ", "sur la table"),
         ("عَنْ", "de, au sujet de", "عَنِ الدَّرْسِ", "au sujet du cours"), ("بِ", "avec, par, dans", "بِالْقَلَمِ", "avec le stylo"),
         ("لِ", "pour, à", "لِلْمُعَلِّمِ", "pour le professeur"), ("كَ", "comme", "كَالْقَمَرِ", "comme la lune")]
KIT = ["كِتَابُهُ", "كِتَابُهُمَا", "كِتَابُهُمْ", "كِتَابُهَا", "كِتَابُهُمَا", "كِتَابُهُنَّ", "كِتَابُكَ", "كِتَابُكِ", "كِتَابُكُمَا", "كِتَابُكُمْ", "كِتَابُكُنَّ", "كِتَابِي", "كِتَابُنَا"]
QCM = [("🏠", "dans la maison", ["فِي الْبَيْتِ", "عَلَى الْبَيْتِ", "إِلَى الْبَيْتِ"]), ("🪑", "sur la table", ["عَلَى الطَّاوِلَةِ", "فِي الطَّاوِلَةِ", "مِنَ الطَّاوِلَةِ"]),
       ("🏫", "vers l’école", ["إِلَى الْمَدْرَسَةِ", "مِنَ الْمَدْرَسَةِ", "عَنِ الْمَدْرَسَةِ"]), ("🕌", "de la mosquée (je viens)", ["مِنَ الْمَسْجِدِ", "إِلَى الْمَسْجِدِ", "فِي الْمَسْجِدِ"]),
       ("✏️", "avec le stylo", ["بِالْقَلَمِ", "عَلَى الْقَلَمِ", "مِنَ الْقَلَمِ"]), ("👨‍🏫", "pour le professeur", ["لِلْمُعَلِّمِ", "مِنَ الْمُعَلِّمِ", "عَنِ الْمُعَلِّمِ"])]

def harf():
    pt = table(["Préposition", "Sens", "Exemple"], [[ar(p[0]), p[1], ar(p[2]) + f" <small>({p[3]})</small>"] for p in PREPS])
    kit = table(["Logo", "الضمير", "كِتَاب + pronom"], [[PRON[i][0], ar(PRON[i][1]), ar(KIT[i])] for i in range(13)])
    fi = prep_forms("فِي")
    screens = [
        ("Le petit mot relie les mots", f"<p>Le <b>petit mot</b> (الحَرْف) ne dit ni une chose ni une action : il <b>relie</b> les mots. {ar('فِي')}, {ar('مِنْ')}, {ar('عَلَى')}…</p><p>Aujourd’hui : les prépositions, <b>حُرُوفُ الجَرِّ</b>.</p>"),
        ("Les prépositions principales", "<p>Apprends ces 8 petits mots :</p>" + pt),
        ("Après la préposition : la Kasra", f"<p>Le nom qui suit une préposition se termine par une <b>Kasra</b> (ـِ) :</p><p>{ar('الْبَيْتُ')} → {ar('فِي الْبَيْتِ')}</p><p>Regarde la dernière lettre : elle change de voyelle.</p>"),
        ("Avec un pronom attaché", "<p>On peut attacher un pronom au petit mot : « dans » + « lui » = « en lui ». C’est la même idée que pour un nom, ici avec <b>كِتَاب</b> (livre) :</p>" + kit),
        ("La préposition « فِي » avec les pronoms", "<p>Même principe avec la préposition :</p>" + table(["Logo", "الضمير", "فِي + pronom"], [[PRON[i][0], ar(PRON[i][1]), ar(fi[i])] for i in range(13)]))]
    ex = [{"group": "qcm", "title": "Choisis le bon petit mot", "rows": [{"a": q[0], "b": q[1], "c": "", "answer": q[2][0], "choices": q[2][1:2] + q[2][:1] + q[2][2:] if i % 2 else q[2]} for i, q in enumerate(QCM)]},
          {"group": "livre", "title": "Pronoms sur « livre » كِتَاب", "rows": rows(0, KIT)}]
    for p in ["فِي", "مِنْ", "إِلَى", "عَلَى", "لِ"]:
        ex.append({"group": p, "title": f"{p} + pronom", "rows": rows(0, prep_forms(p))})
    return {"kind": "harf", "title": "Le petit mot : les prépositions", "ar": "حُرُوفُ الجَرِّ", "color": "#e08a00", "screens": screens, "ex": ex,
            "groups": ["qcm", "livre", "فِي", "مِنْ", "إِلَى", "عَلَى", "لِ"]}

COURS = {"verbe": verbe, "harf": harf}
