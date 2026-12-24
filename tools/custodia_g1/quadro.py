# -*- coding: utf-8 -*-
"""Perna 4 — o QUADRO e as pernas que o selo já puxa (C19, C20). O quadro (`tools\\estado_do_organismo.py`) é a MEDIDA FINAL: cada superfície
contra o selo do Nós. G1 o lê (leitura) e, em `executar`, o roda ao fim — junto com o Nós vivo (`NOS_VIVO\\construir.py`).

Mapa item do quadro -> passo (a ligação «critério = linha do quadro» do desenho do organismo), ESPEC_CENTRAL C19:
  cofre e kernel vNNN -> C3 · «runner lê o cofre» (_medir_vNNN_custodia) -> C6 · «último resultado do runner» -> C7 · VERSAO_DA_CAMADA -> C8 · «dispositivos
  com a camada» 16/16 -> C9 · «FINAL regerados depois da camada» 16/16 -> C10 · ledger -> C12 · Atlas «A CUSTÓDIA DA vNNN» -> C13 · git da Central -> C14 ·
  snapshot posterior ao selo -> C5 · Central pública -> C18 · rota custodia.vNNN -> C16 (a rota só entra DEPOIS do push e da conferência final),
  linha do MEMORY.md e handoff-vNNN-custodia.md -> C13/C16 · nos_vivo.sqlite3 -> C19 · Bancada Um, ACTIVE.json e memória científica da fila -> C20.
C20 só CONFERE (espera limitada e configurável): o selo já puxou a Bancada Um e a memória canônica da fila; G1 nunca executa nem reinicia serviço.
C21 (achado do cético final, 24/10/2026: «a perna do app não é automatizada») só CONFERE, sem construir: a release instalada no app (`iald_nucleo_fixo.json` →
`operational_core.current_release`, com o `release_source_sha256` = o pino do selo) contra a versão. Defasada = decisão do OPERADOR (código 5), com a instrução do pipeline
(`work\\iald_vNNN_<data>\\app`, fase A/B; construtor ≠ revisor; troca do serviço pelo operador). G1 nunca roda o pipeline, nunca instala, nunca reinicia o serviço.

FRESCOR DO QUADRO (achado dos céticos, 24/10/2026): decidir por um quadro VELHO deu planos diferentes para o mesmo mundo (7 pendências com o quadro das
09:32, 4 com o das 11:27). Agora toda marca que lê o quadro exige `medido_em` >= o maior entre o selo e a última modificação das superfícies DO PASSO
(os «marcos»); quadro velho vira INDETERMINADO («remedir»). Em `executar` o quadro velho é REMEDIDO antes de decidir (Passo.usa_quadro: E12 e C18; C19 remede por si), nunca em `planejar`.
O que é do OPERADOR (build/distribuição do app, depósito Zenodo, painel da hospedagem) não conta como DEFASADO de G1: vai para as decisões do operador."""
import glob
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime

from . import util
from .motor import Passo, aplicado, falta, superado, superado_rel, indeterminado, operador
from .util import Parar, FalhaLeitura

MAPA_ITEM_PASSO = {"Central privada": "C3..C14", "Espelho": "E03..E12", "Espelho (GitHub raw)": "E12", "Site (fonte)": "E13..E18", "Site (ar)": "E18",
                   "Central pública": "C18", "Central pública (ar)": "C18", "Mapa de rotas": "C16", "Memória da gerência": "C13/C16", "Nós vivo": "C19",
                   "Linhagem": "(Nós)", "App (fila científica)": "C20", "App IALD (ciência própria)": "C21"}
INSTRUCAO_DO_APP = ("pipeline work\\iald_%s_<data>\\app (fase A/B; construtor ≠ revisor; troca do serviço pelo operador). "
                    "G1 só CONFERE: não constrói, não instala, não reinicia o serviço")

# superfícies cujo «DEFASADO» é DECISÃO/ATO do operador (o item do quadro diz: «build do app», «depósito é ato do operador», «painel da hospedagem»)
SUPERFICIES_DO_OPERADOR = ("App IALD (ciência própria)", "Zenodo", "iald.ia.br")


def caminho_quadro(ctx):
    return ctx.c.CEN / "organismo" / "ESTADO_DO_ORGANISMO.json"


def ler_quadro(ctx):
    p = caminho_quadro(ctx)
    return util.ler_json(p) if p.is_file() else None


def do_operador(item):
    """O item do quadro é do operador (estado PENDENTE_OPERADOR, ou superfície operada por ele)?"""
    return item.get("estado") == "PENDENTE_OPERADOR" or item.get("superficie") in SUPERFICIES_DO_OPERADOR


def classificar(q):
    """(defasados de G1, falhas de G1, do operador): DEFASADO/FALHA fora das superfícies do operador pesam para G1; as do operador vão à parte."""
    defas, falhas, ops = [], [], []
    for i in q.get("itens", []):
        if i["estado"] in ("DEFASADO", "FALHA", "PENDENTE_OPERADOR"):
            if do_operador(i):
                ops.append(i)
            elif i["estado"] == "DEFASADO":
                defas.append(i)
            elif i["estado"] == "FALHA":
                falhas.append(i)
    return defas, falhas, ops


def _txt_item(i):
    return "%s / %s: esperado %s, achado %s (%s)" % (i["superficie"], i["item"][:90], str(i.get("esperado"))[:40], str(i.get("achado"))[:40], i["estado"])


def itens_do_operador(ctx):
    """Decisões do operador que o quadro enxerga (app, Zenodo, painel). Só do quadro NÃO anterior ao selo: quadro de outra versão não fala desta."""
    q = ler_quadro(ctx)
    if not q:
        return []
    ts = util.instante(ctx.selo_nos.get("timestamp"))
    t = util.instante(q.get("medido_em"))
    if t is None or (ts is not None and t < ts):
        return []
    return [{"origem": "quadro de %s" % q.get("medido_em"), "texto": _txt_item(i)} for i in classificar(q)[2]]


# =================================================================== frescor
def fresco(q, marcos):
    """(ok, motivo): `medido_em` do quadro >= o MAIOR dos marcos [(rótulo, datetime|None)]. Marco None é ignorado. Sem `medido_em` legível = velho."""
    t = util.instante((q or {}).get("medido_em"))
    if t is None:
        return False, "o quadro não tem medido_em legível"
    ms = [(r, m) for r, m in marcos if m is not None]
    if not ms:
        return True, ""
    r, m = max(ms, key=lambda x: x[1])
    if t < m:
        return False, "o quadro (medido em %s) é anterior a %s (%s): remedir o quadro (C19)" % (util.fmt_instante(t), r, util.fmt_instante(m))
    return True, ""


def marco_selo(ctx):
    return ("ao selo", util.instante(ctx.selo_nos.get("timestamp")))


def marcos_e12(ctx):
    h = util.commit_da_custodia(ctx.c.TB, ctx.versao)
    return [marco_selo(ctx), ("ao commit do espelho", util.data_do_commit(ctx.c.TB, h) if h else None)]


def marcos_c18(ctx):
    c = ctx.c
    ms = [marco_selo(ctx), ("à última modificação de /central/ no site", util.mtime_max([c.SITE / "central"])),
          ("à última modificação de llms/sitemap do site", util.mtime_max([c.SITE / n for n in ("llms.txt", "llms-full.txt", "sitemap.xml")]))]
    if c.PUB.is_dir():
        for repo in sorted(c.PUB.glob("central-publica*")):
            if (repo / ".git").exists():
                ms.append(("ao último commit de %s" % repo.name, util.data_do_commit(repo, "HEAD")))
    return ms


def marcos_c19(ctx):
    """A medida FINAL vem depois de tudo: do Nós vivo, dos dois commits da custódia, da última subida verificada e da conferência final."""
    from . import site
    c = ctx.c
    nv = c.NOS_VIVO / "nos_vivo.sqlite3"
    ms = [marco_selo(ctx), ("ao nos_vivo.sqlite3", datetime.fromtimestamp(nv.stat().st_mtime) if nv.is_file() else None)]
    for rot, repo in (("ao commit do espelho", c.TB), ("ao commit da Central", c.CEN)):
        h = util.commit_da_custodia(repo, ctx.versao)
        ms.append((rot, util.data_do_commit(repo, h) if h else None))
    ms.append(("à última subida verificada do site", site.instante_da_ultima_subida(ctx)))
    cf = [d / ("CONFERENCIA_FINAL_%s.json" % ctx.versao) for d in c.pastas_trabalho_existentes(ctx.versao)]
    ms.append(("à conferência final", util.mtime_max([p for p in cf if p.is_file()])))
    return ms


# C19 não entra: ELE é quem remede (sua marca vira FALTA com o quadro velho e o aplicador constrói o Nós vivo e remede)
MARCOS = {"E12": marcos_e12, "C18": marcos_c18}


def remedir(ctx):
    """Roda `tools\\estado_do_organismo.py` (o MESMO comando de C19). O quadro é o instrumento de medida; os arquivos ESTADO_DO_ORGANISMO.* são derivados.
    rc 0/1/2 são resultados da medida (OK / DEFASADO / FALHA de leitura); qualquer outro é falha do instrumento: PARA."""
    c = ctx.c
    args = [str(c.PYTHON), "-X", "utf8", "tools/estado_do_organismo.py"] + ([] if ctx.rede else ["--sem-rede"])
    r = util.rodar(args, cwd=c.CEN, timeout=900)
    if r["rc"] not in (0, 1, 2) or ler_quadro(ctx) is None:
        raise Parar("o instrumento do quadro (estado_do_organismo.py) falhou (rc %s)" % r["rc"], r["saida"].strip().splitlines()[-4:])
    ctx._cache_j.clear()
    return ler_quadro(ctx)


def garantir_fresco(ctx, p):
    """Antes de decidir por um quadro, em `executar`: se ele é anterior aos marcos do passo, REMEDE. Devolve True se remediu."""
    if p.id == "E12" and ctx.rede:
        return False                     # com --rede/--publicar a marca de E12 lê o raw direto: não depende do quadro
    f = MARCOS.get(p.id)
    q = ler_quadro(ctx)
    if f is not None and q is not None and fresco(q, f(ctx))[0]:
        return False
    remedir(ctx)
    return True


def item_do_quadro(ctx, superficie, item, marcos=()):
    """Marca a partir do JSON do último quadro (leitura): OK -> aplicado; DEFASADO -> falta; quadro velho (anterior ao selo ou aos `marcos`) ou item
    em FALHA -> INDETERMINADO (nunca se decide por quadro velho)."""
    q = ler_quadro(ctx)
    if not q:
        return indeterminado("sem ESTADO_DO_ORGANISMO.json: rode o quadro (C19) ou passe --rede")
    ok, motivo = fresco(q, [marco_selo(ctx)] + list(marcos))
    if not ok:
        return indeterminado(motivo)
    for i in q["itens"]:
        if i["superficie"] == superficie and i["item"] == item:
            if i["estado"] == "OK":
                return aplicado("quadro de %s: %s" % (q["medido_em"], i["achado"][:60]))
            if i["estado"] == "FALHA":
                return indeterminado("quadro de %s: FALHA de leitura (%s); rode o quadro com rede" % (q["medido_em"], i["achado"][:60]))
            return falta("quadro de %s: %s (%s)" % (q["medido_em"], i["estado"], i["achado"][:60]))
    return indeterminado("o quadro não tem o item «%s / %s»" % (superficie, item))


# =================================================================== C19 — Nós vivo e quadro do organismo
def _ja_c19(ctx):
    nv = ctx.c.NOS_VIVO / "nos_vivo.sqlite3"
    if not ctx.corrente:
        return superado_rel("o quadro mede a versão corrente do Nós (G1 não tem artefato do quadro desta versão)")
    ts = util.instante(ctx.selo_nos.get("timestamp"))
    if not nv.is_file() or datetime.fromtimestamp(nv.stat().st_mtime) < ts:
        return falta("nos_vivo.sqlite3 não foi gravado depois do selo (%s)" % ctx.selo_nos.get("timestamp"))
    q = ler_quadro(ctx)
    if not q:
        return falta("sem ESTADO_DO_ORGANISMO.json")
    ok, motivo = fresco(q, marcos_c19(ctx))
    if not ok:
        return falta(motivo)
    defas, falhas, ops = classificar(q)
    if defas or falhas:
        return falta("quadro de %s: %d DEFASADO e %d FALHA de G1 (ex.: %s)" % (q.get("medido_em"), len(defas), len(falhas), _txt_item((defas + falhas)[0])[:110]))
    res = q.get("resumo", {})
    return aplicado("quadro de %s: %s%s" % (q.get("medido_em"), ", ".join("%s %s" % (k, v) for k, v in sorted(res.items())),
                                            ("; %d do operador à parte (app, Zenodo, painel)" % len(ops)) if ops else ""))


TORRE_DIR = "C:/IALD/TORRE_IALD"
PINOS_DO_JEV = ("jev.contrato.sha256", "jev.release")


def _pino_mudado(item):
    m = re.match(r"pino (\S+) igual ao contrato", item.get("item") or "")
    return m.group(1) if m else "?"


def torre_regenerar_se_so_o_jev(versao, python, torre_dir=TORRE_DIR, rodar=None):
    """[23/12/2026, claude-site-custodia; lição 13 da custódia v419, recibo work\\custodia_v419_23dez\\RECIBO_TORRE_REGENERADA_v419.json]
    O C19 gera TORRE_<vNNN>.json só quando ele falta. Se o contrato nasceu ANTES do contrato do JEV da versão, os dois pinos do JEV ficam em
    None e, quando o JEV chega, a medida da Torre pede “regenerar”. Regenera SÓ neste caso: (1) o contrato tem os dois pinos do JEV em None;
    (2) o ensaio `torre.py medir` não tem FALHA nem código fora de 0/1, e a MEDIDA_ULTIMA.json lida é DESTE ensaio (o carimbo medido_em não
    é anterior ao começo da chamada; leitura da gerência c1, 23/12/2026); (3) os pinos mudados são EXATAMENTE os dois do JEV. Depois de
    `torre.py gerar` (que guarda os bytes do contrato anterior), confere que o contrato novo fixa o arquivo do JEV que a própria Torre
    escolheu; se não fixar, Parar. Devolve None quando não há o que fazer (pinos já fixados, ou o JEV da versão ainda não chegou);
    {"regenerou": False, "motivo": ...} quando há mudança que não é só do JEV (a Torre fica como está e o quadro mostra o resto)."""
    rodar = rodar or util.rodar
    cp = os.path.join(torre_dir, "TORRE_%s.json" % versao)
    pin = util.ler_json(cp)["pinos"]["pinados"]
    if any(pin.get(k) is not None for k in PINOS_DO_JEV):
        return None
    t0 = int(time.time())
    r = rodar([str(python), "-X", "utf8", os.path.join(torre_dir, "torre.py"), "medir"], cwd=torre_dir, timeout=300)
    med = util.ler_json(os.path.join(torre_dir, "MEDIDA_ULTIMA.json"))
    try:
        carimbo = int(time.mktime(time.strptime(str(med.get("medido_em")), "%Y-%m-%d %H:%M:%S")))
    except (TypeError, ValueError, OverflowError):
        carimbo = None
    if carimbo is None or carimbo < t0:
        return {"regenerou": False, "motivo": ("a MEDIDA_ULTIMA.json não é deste ensaio (medido_em %s; o ensaio começou em %s; código do medir %s): "
                                               "a Torre fica como está") % (med.get("medido_em"), time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t0)), r.get("rc"))}
    itens = med.get("itens") or []
    falhas = [i for i in itens if i.get("estado") == "FALHA"]
    mudados = sorted({_pino_mudado(i) for i in itens if i.get("superficie") == "Pinos" and i.get("estado") == "DEFASADO"})
    if not mudados and not falhas and r.get("rc") in (0, 1):
        return None
    if r.get("rc") not in (0, 1) or falhas or mudados != sorted(PINOS_DO_JEV):
        return {"regenerou": False, "motivo": "ensaio torre.py medir (código %s): %d FALHA, pinos mudados %s; não é só o JEV: a Torre fica como está"
                % (r.get("rc"), len(falhas), mudados)}
    antes = util.sha256_arquivo(cp)
    g = rodar([str(python), "-X", "utf8", os.path.join(torre_dir, "torre.py"), "gerar"], cwd=torre_dir, timeout=300)
    novo = util.ler_json(cp)
    pn = novo["pinos"]["pinados"]
    arq = ((novo.get("jev") or {}).get("contrato") or {}).get("arquivo")
    if not arq or not os.path.isfile(arq) or pn.get("jev.release") != versao or pn.get("jev.contrato.sha256") != util.sha256_arquivo(arq):
        raise Parar("torre.py gerar (código %s) não fixou o contrato do JEV da versão em TORRE_%s.json" % (g.get("rc"), versao))
    return {"regenerou": True, "ensaio_rc": r.get("rc"), "gerar_rc": g.get("rc"), "contrato_anterior_sha256": antes,
            "contrato_novo_sha256": util.sha256_arquivo(cp), "jev_contrato": arq, "jev_sha256": pn.get("jev.contrato.sha256")}


def _ap_c19(ctx):
    c = ctx.c
    r1 = util.rodar([str(c.PYTHON), "-X", "utf8", str(c.NOS_VIVO / "construir.py")], cwd=c.NOS_VIVO, timeout=300)
    if r1["rc"] != 0:
        raise Parar("NOS_VIVO\\construir.py falhou", r1["saida"].strip().splitlines()[-4:])
    # 02/11/2026 (v405): o contrato da Torre nasce a cada versão selada (README da Torre); sem ele o quadro dá FALHA. rc 1 de `gerar` = há DEFASADO, e a medida segue no quadro
    torre = os.path.join("C:/IALD/TORRE_IALD", "TORRE_%s.json" % ctx.versao)
    if not os.path.isfile(torre):
        util.rodar([str(c.PYTHON), "-X", "utf8", "C:/IALD/TORRE_IALD/torre.py", "gerar"], cwd="C:/IALD/TORRE_IALD", timeout=300)
        if not os.path.isfile(torre):
            raise Parar("torre.py gerar não criou %s" % os.path.basename(torre))
    # 23/12/2026 (claude-site-custodia; lição 13 da custódia v419): o contrato pode ter nascido antes do contrato do JEV da versão
    torre_jev = torre_regenerar_se_so_o_jev(ctx.versao, c.PYTHON)
    q = remedir(ctx)
    defas, falhas, ops = classificar(q)
    nota = ["Torre: %s" % torre_jev["motivo"]] if torre_jev and not torre_jev.get("regenerou") else []
    if falhas:
        raise Parar("o quadro tem %d FALHA(s) de leitura em superfícies de G1" % len(falhas), [_txt_item(i) for i in falhas[:12]] + nota)
    if defas:
        raise Parar("o quadro tem %d itens DEFASADOS (fora os do operador): a custódia não está completa" % len(defas), [_txt_item(i) for i in defas[:12]] + nota)
    saida = {"resumo": q.get("resumo", {}), "pendente_do_operador": [_txt_item(i) for i in ops]}
    if torre_jev:
        saida["torre_jev"] = torre_jev
    return saida


# =================================================================== C20 — as pernas que o selo já puxa (só conferir)
_VEREDITO_DE_APLICACAO = re.compile(r"REPINADA_B\d+(__CANDIDATA_TARDIA_V\d+)?(__SALTO_v\d{3,4}_v\d{3,4})?__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", re.ASCII)


def _veredito_de_aplicacao(veredito):
    """[14/12/2026, claude-site-custodia; sugestão do Codex da Interface no canal da Bancada, work\\bancada_custodia_14dez\\001_CODEX.md, e a
    revisão independente] True só para a família EXATA de vereditos de aplicação que o emissor escreve (sincronizar_bancada.py):
    REPINADA_B<n>[__CANDIDATA_TARDIA_V<nnn>][__SALTO_<de>_<ate>]__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO. Antes o teste era por pedaço
    de texto ("APLICADA" in veredito), que casaria também com NAO_APLICADA. Os 20 recibos de produção em disco (v392 a v415) são desta família;
    se o emissor mudar a gramática, esta leitura recusa (visível) e tem de ser revista junto."""
    return isinstance(veredito, str) and bool(_VEREDITO_DE_APLICACAO.fullmatch(veredito))


def _pernas_do_selo(ctx):
    c, v = ctx.c, ctx.versao
    out = {}
    rec = sorted(glob.glob(str(c.BU / "estado" / "sincronizacao" / ("RECIBO_SINCRONIZACAO_%s_*.json" % v))))
    if not rec:
        # AO LADO (13/12/2026, claude-site-custodia; custódia v416): o C20 conferia esta perna sem conhecer a decisão do operador de publicar a
        # versão sem o B(n) (decisoes\BN_DISPENSADO_<versão>.json, a fala pinada por sha256), que o B1 (_ja_b1) e o quadro do organismo
        # (estado_do_organismo.py, «DISPENSADO_PELO_OPERADOR») já honram: esperava 600 s por um recibo que, pela decisão, não existe. Com a decisão
        # válida, a perna conta como dispensada, DITA por extenso; sem ela (ou com a fala que não confere), segue «ausente» (fail-closed).
        from .espelho_pares import _bn_dispensado
        if _bn_dispensado(c, v):
            out["Bancada Um (recibo de sincronização)"] = (True, "sem recibo: o B(n) da %s NÃO rodou, DISPENSADO pelo operador (decisoes\\BN_DISPENSADO_%s.json); "
                                                                 "a passagem da Bancada para a %s é do executor, depois da publicação" % (v, v, v))
        else:
            out["Bancada Um (recibo de sincronização)"] = (False, "ausente")
    else:
        d = util.ler_json(rec[-1])
        if not isinstance(d, dict):       # recibo que não é objeto JSON: não é recibo de produção (antes, AttributeError)
            d = {}
        prod = d.get("producao") is True and d.get("sandbox") is False and d.get("modo") == "aplicar" and _veredito_de_aplicacao(d.get("veredito")) and d.get("versao_alvo") == v
        out["Bancada Um (recibo de sincronização)"] = (prod, "%s%s" % (os.path.basename(rec[-1]), "" if prod else
                                                                      " — NÃO é recibo de produção aplicado (producao=%s sandbox=%s modo=%s versao_alvo=%s veredito=%s)" % (
                                                                          d.get("producao"), d.get("sandbox"), d.get("modo"), d.get("versao_alvo"), re.sub(r"[^\x20-\x7e]", "?", str(d.get("veredito")))[:120])))
    act = c.CEN / "Chatgpt" / "IALD_ORQUESTRACAO_20260923" / "state" / "canonical_memory" / "ACTIVE.json"
    if not act.is_file():
        out["memória canônica da fila/app (ACTIVE.json)"] = (False, "ACTIVE.json ausente")
    else:
        a = util.ler_json(act)
        rel = a.get("release")
        ok_rel = bool(rel) and util.versao_num(rel) >= util.versao_num(v)        # uma versão mais nova já puxada supera esta (versão histórica)
        det = "release %s%s" % (rel, "" if rel == v else (" (>= %s)" % v if ok_rel else " (!= %s)" % v))
        if ok_rel:
            rd = act.parent / "releases" / str(a.get("epoch") or "")
            mf = rd / "manifest.json"
            if rel == v:
                if mf.is_file() and util.sha256_arquivo(mf) == a.get("manifest_sha256"):
                    det += "; manifest.json do release confere com ACTIVE.manifest_sha256"
                else:
                    ok_rel, det = False, det + "; o manifest.json do release NÃO confere com ACTIVE.manifest_sha256 (ou não existe)"
            else:
                if not list((act.parent / "releases").glob("%s_*/manifest.json" % v)):
                    ok_rel, det = False, det + "; sem releases\\%s_*\\manifest.json" % v
        out["memória canônica da fila/app (ACTIVE.json)"] = (ok_rel, det)
    # 29/10/2026 (gerência c1): a fila entrega em scientific_memory_sync_*_vNNN[_Rk]\ e o recibo pode chamar-se DELIVERY_R1,
    # DELIVERY_TECHNICAL_R1, DELIVERY_FINAL_R1 ou DELIVERY_ACCEPTED_R1 (na v404: _R2 e DELIVERY_TECHNICAL_R1). Lê-se o mais novo
    # cujo JSON traga release == vNNN e status ACTIVATED…; antes, o nome fixo deixava a perna «ausente» com a entrega feita.
    dl = sorted(glob.glob(str(c.CEN / "work" / ("scientific_memory_sync_*_%s*" % v) / "DELIVERY_*R1.json")), key=os.path.getmtime)
    if not dl:
        out["memória científica da fila (DELIVERY_R1.json)"] = (False, "ausente")
    else:
        ok, det = False, "nenhum recibo legível"
        for p_dl in reversed(dl):
            try:
                d = util.ler_json(p_dl)
            except Exception as e:
                det = "%s/%s: ilegível (%s)" % (os.path.basename(os.path.dirname(p_dl)), os.path.basename(p_dl), e.__class__.__name__)
                continue
            ok = str(d.get("status", "")).startswith("ACTIVATED") and d.get("release") == v
            det = "%s/%s: %s%s" % (os.path.basename(os.path.dirname(p_dl)), os.path.basename(p_dl), d.get("status"), "" if ok else " — release %s != %s" % (d.get("release"), v))
            if ok:
                break
        out["memória científica da fila (DELIVERY_R1.json)"] = (ok, det)
    return out


def _ja_c20(ctx):
    pernas = _pernas_do_selo(ctx)
    faltam = [k for k, (ok, _) in pernas.items() if not ok]
    if not faltam:
        return aplicado("; ".join("%s: %s" % (k, d) for k, (_, d) in pernas.items()))
    return falta("DEFASADO no organismo: %s" % "; ".join("%s (%s)" % (k, pernas[k][1]) for k in faltam))


def _ap_c20(ctx, espera_s=600, passo_s=20):
    """Só CONFERE, com espera limitada (10 min, configurável por G1_ESPERA_PERNAS): nunca executa nem reinicia serviço."""
    espera = int(os.environ.get("G1_ESPERA_PERNAS") or espera_s)
    t0 = time.time()
    while True:
        pernas = _pernas_do_selo(ctx)
        faltam = [k for k, (ok, _) in pernas.items() if not ok]
        if not faltam:
            return {k: d for k, (_, d) in pernas.items()}
        if time.time() - t0 >= espera:
            raise Parar("o selo não puxou todas as pernas depois de %d s (DEFASADO visível; não bloqueia o commit, bloqueia dizer «concluída» no t3)" % espera,
                        ["%s (%s)" % (k, pernas[k][1]) for k in faltam])
        time.sleep(passo_s)


# =================================================================== C21 — a perna do APP (só conferir, nunca construir)
def release_do_app(ctx):
    """(release, release_source_sha256, outras_pecas) lidos de `iald_nucleo_fixo.json` do app: `operational_core.current_release` é a release instalada e o `release_source_sha256` é o sha256
    do `um.py` de que ela saiu; `outras_pecas` = {active_cluster|jev_control: release}. Arquivo ausente/ilegível ou sem a release = FalhaLeitura (nunca «em dia»)."""
    p = ctx.c.APP / "iald_nucleo_fixo.json"
    d = util.ler_json(p)
    oc = d.get("operational_core") if isinstance(d, dict) else None
    rel = (oc or {}).get("current_release")
    if not isinstance(rel, str) or not re.fullmatch(r"v\d{3,}", rel):
        raise FalhaLeitura("%s: operational_core.current_release ausente ou ilegível (%r)" % (p.name, rel))
    outras = {k: d[k]["release"] for k in ("active_cluster", "jev_control") if isinstance(d.get(k), dict) and isinstance(d[k].get("release"), str) and re.fullmatch(r"v\d{3,}", d[k]["release"])}
    return rel, (oc or {}).get("release_source_sha256"), outras


def _ja_c21(ctx):
    rel, src, outras = release_do_app(ctx)
    nr = util.versao_num(rel)
    corrente = ctx.selo_nos["um_version"]
    instr = INSTRUCAO_DO_APP % corrente           # o pipeline do app é o da versão CORRENTE do selo, nunca o de uma versão histórica
    if nr < ctx.n:
        return operador("DEFASADO: o app instalado está na release %s; a versão é %s%s. Decisão do OPERADOR: %s" % (
            rel, ctx.versao, "" if ctx.corrente else " (histórica; o selo corrente é %s)" % corrente, instr))
    if nr == ctx.n:
        pin = ctx.pin_completo
        igual = (src == pin) if pin else (bool(src) and str(src).startswith(ctx.pin16))
        if not igual:
            return operador("o app diz release %s, mas o release_source_sha256 (%s…) NÃO é o pino do selo de %s (%s…): instalação de OUTRO um.py. Decisão do OPERADOR: %s" % (
                rel, str(src)[:16], ctx.versao, (pin or ctx.pin16)[:16], instr))
        base = aplicado("app: operational_core.current_release = %s e release_source_sha256 = o pino do selo (%s…)" % (rel, ctx.pin16))
    else:
        base = superado("o app já está na release %s (posterior a %s)" % (rel, ctx.versao))
    atras = sorted("%s %s" % (k, r) for k, r in outras.items() if util.versao_num(r) < nr)
    if atras:
        return operador("instalação do app incoerente: o núcleo operacional diz %s, mas %s. Decisão do OPERADOR: %s" % (rel, "; ".join(atras), instr))
    return base


# =================================================================== A1 e B1 — o app e a Bancada na ordem do operador (20/11/2026)
# AO LADO (20/11/2026, claude-site-custodia). A ordem do operador (ver motor.montar_plano) põe o app (5) e a Bancada (6) depois do site e
# das conexões, e antes da Central. A1 PEDE ao dono do app a release da versão, uma vez, pelo canal que a gerência fixar na entrega
# (cadeia_de_selo\vNNN\ENTREGA_A_CUSTODIA_vNNN.json, campo `app.canal`); sem canal, o pedido vai como AVISO no quadro do programa e o texto
# fica pronto para o operador colar. A1 nunca constrói, instala ou reinicia o app (isso é do dono do app); a instalação se confere no C21.
# B1 CONFERE a Bancada: o recibo de produção aplicado, os três recibos do B(n) da versão e o contrato servido ao vivo (GET /api/contratos;
# NUNCA /api/estado nem --check, que criam contexto CUDA no servidor). O B(n) é da gerência, na cadeia; B1 não liga, não para e não aplica.
ENTREGA_NOME = "ENTREGA_A_CUSTODIA_%s.json"
IALD_PY = r"C:\IALD\PROGRAMA_IALD\iald.py"
URL_CONTRATOS = "http://127.0.0.1:18777/api/contratos"
PEDIDO_APP = """# Pedido ao dono do app: a release {versao}

De: {ator} (a custódia), em {hora}, pela ordem do operador de 20/11/2026 (bytes em `{ordem}`, sha256 `{ordem_sha}`):
«assim que entrar atualize tudo, inclusive app e bancada».

Atualize o app e a fila científica com a versão mais recente do um.py, a {versao}, como nas versões anteriores (a sua missão, o seu
construtor e o seu revisor; a autorização permanente da atualização do app é a sua).

- O `um.py` {versao}: sha256 `{pin}` (lido do selo do Nós).
- Publicado no the_boundary: commit `{commit}` (origin/main), conferido pela custódia no raw.
- O site no ar: subida verificada pela custódia ({site}).

A custódia confere a instalação depois, só por leitura: `iald_nucleo_fixo.json` (`operational_core.current_release` = {versao} e
`release_source_sha256` = o pino acima) e o `ACTIVE.json` da memória canônica. Este pedido é enviado uma vez; não se repete.
"""


def _entrega(ctx):
    """A entrega da gerência à custódia (None se não existe). Ilegível = FalhaLeitura (nunca «sem canal» calado)."""
    p = ctx.c.CS / ctx.versao / (ENTREGA_NOME % ctx.versao)
    return util.ler_json(p) if p.is_file() else None


def _app_em_dia(ctx):
    """(em_dia, detalhe): a release instalada do app contra a versão (a mesma leitura do C21)."""
    rel, src, _ = release_do_app(ctx)
    nr = util.versao_num(rel)
    if nr > ctx.n:
        return True, "o app já está na release %s (posterior a %s)" % (rel, ctx.versao)
    if nr == ctx.n and ctx.pin_completo and src == ctx.pin_completo:
        return True, "o app já está na %s, com o pino do selo" % rel
    return False, "app instalado: release %s (source %s…)" % (rel, str(src)[:16])


def _pedido_app(ctx):
    return ctx.W / "app" / ("PEDIDO_APP_%s.json" % ctx.versao)


def _ja_a1(ctx):
    em_dia, det = _app_em_dia(ctx)
    if em_dia:
        return aplicado(det + "; nada a pedir")
    p = _pedido_app(ctx)
    if p.is_file():
        d = util.ler_json(p)
        return aplicado("pedido ao dono do app feito em %s pelo canal %s (enviado: %s); a instalação se confere no C21; %s" % (
            d.get("hora"), (d.get("canal") or {}).get("tipo"), d.get("enviado"), det))
    if not ctx.corrente:
        return superado_rel("versão histórica: o pedido ao app é sempre da versão corrente do selo; %s" % det)
    return falta("pedir ao dono do app a release %s (%s)" % (ctx.versao, det))


def _commit_do_espelho(ctx):
    r = util.rodar(["git", "-C", str(ctx.c.TB), "rev-parse", "HEAD"], timeout=60)
    return r["stdout"].strip() if r["rc"] == 0 else None


def _ap_a1(ctx):
    import hashlib
    from . import site
    v = ctx.versao
    ent = _entrega(ctx) or {}
    canal = dict((ent.get("app") or {}).get("canal") or {"tipo": "quadro"})
    if canal.get("tipo") not in ("quadro", "despachar-codex"):
        raise Parar("canal do app desconhecido na entrega: %r (aceitos: quadro, despachar-codex)" % canal.get("tipo"))
    ordem = ctx.c.CEN / "work" / "custodia_v413_preparo_20nov" / "OPERADOR_20nov_ordem_de_atualizacao_e_handoff_desassistido_v413_verbatim.txt"
    ordem_sha = hashlib.sha256(ordem.read_bytes()).hexdigest() if ordem.is_file() else None
    if not ordem_sha:
        raise Parar("a ordem do operador de 20/11 (bytes) não está em %s: o pedido ao app não sai sem ela" % ordem)
    commit = _commit_do_espelho(ctx)
    m18 = site._ja_e18(ctx)
    hora = util.agora_iso()
    texto = PEDIDO_APP.format(versao=v, ator=ctx.ator, hora=hora, ordem=str(ordem.relative_to(ctx.c.CEN)), ordem_sha=ordem_sha,
                              pin=ctx.pin_completo, commit=commit, site=("%s: %s" % (m18.estado, m18.detalhe[:160])))
    pasta = _pedido_app(ctx).parent
    pasta.mkdir(parents=True, exist_ok=True)
    md = pasta / ("PEDIDO_APP_%s.md" % v)
    util.escrever_atomico(md, texto.encode("utf-8"), backup=True)
    rec = {"esquema": "pedido_app/1", "versao": v, "pin": ctx.pin_completo, "commit_espelho": commit, "hora": hora, "ator": ctx.ator, "canal": canal,
           "texto": str(md), "texto_sha256": util.sha256_arquivo(md), "ordem": str(ordem), "ordem_sha256": ordem_sha}
    if canal["tipo"] == "despachar-codex":
        cmd = [str(ctx.c.PYTHON), "-X", "utf8", IALD_PY, "despachar-codex", "--thread", str(canal["thread"]), "--arquivo", str(md), "--quem", ctx.ator]
    else:
        dados = {"versao": v, "um_py": ctx.pin_completo, "commit_espelho": commit, "pedido": str(md), "pedido_sha256": rec["texto_sha256"],
                 "ordem_do_operador": str(ordem), "ordem_sha256": ordem_sha}
        cmd = [str(ctx.c.PYTHON), "-X", "utf8", IALD_PY, "anotar", "--quem", ctx.ator, "--tipo", "AVISO_APP_PODE_ATUALIZAR", "--dados", json.dumps(dados, ensure_ascii=False)]
    if canal.get("unidade"):
        cmd += ["--unidade", str(canal["unidade"])]
    try:
        r = util.rodar(cmd, timeout=180)
        rec.update(enviado=(r["rc"] == 0), rc=r["rc"], saida=r["saida"][-600:])
    except Exception as e:  # noqa: BLE001 — timeout ou queda no meio: o envio é INCERTO e não se repete (regra da ACOM)
        rec.update(enviado="incerto", rc=None, saida=repr(e)[:600])
    util.escrever_atomico(_pedido_app(ctx), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"), backup=True)
    if rec["enviado"] is False:
        raise Parar("o pedido ao dono do app não foi aceito pelo canal %s (rc %s); o recibo ficou em %s e não se reenvia sem olhar" % (
            canal["tipo"], rec["rc"], _pedido_app(ctx)), [rec["saida"][-300:]])
    return {"canal": canal["tipo"], "enviado": rec["enviado"], "pedido": str(md)}


def _procurar_chave(d, chave, prof=0):
    """O primeiro valor de `chave` num JSON aninhado (o formato de /api/contratos não é contrato desta custódia)."""
    if prof > 6:
        return None
    if isinstance(d, dict):
        if chave in d and isinstance(d[chave], (str, int)):
            return d[chave]
        for x in d.values():
            r = _procurar_chave(x, chave, prof + 1)
            if r is not None:
                return r
    elif isinstance(d, list):
        for x in d[:50]:
            r = _procurar_chave(x, chave, prof + 1)
            if r is not None:
                return r
    return None


def bancada_ao_vivo_lida(timeout=8):
    """[14/12/2026, claude-site-custodia; sugestão do Codex da Interface no canal da Bancada, 001_CODEX.md, e a revisão independente] A leitura
    inteira de GET /api/contratos — só leitura, nunca POST, nunca /api/estado. Separa o que o detalhe antigo juntava em "HTTP 200": o HTTP, a
    PRONTIDÃO (ok e science_ready, quando a resposta os traz) e a VERSÃO servida. Quando a Bancada recusa, o código da recusa vai para o
    detalhe; o campo de erro NÃO vai (traz caminho da casa). O formato de /api/contratos segue não sendo contrato desta custódia: chave
    ausente não reprova; chave presente só conta como pronta com o True exato ("false", 0 e null reprovam). Versão e deployment só saem no
    formato esperado; fora dele ficam None e o detalhe diz."""
    out = {"http": None, "ok": None, "science_ready": None, "codigo": None, "versao": None, "deployment_id": None, "detalhe": ""}
    try:
        with urllib.request.urlopen(URL_CONTRATOS, timeout=timeout) as r:
            raw = r.read(2_000_001)
            out["http"] = r.status
        if len(raw) > 2_000_000:
            out["detalhe"] = "resposta grande demais"
            return out
        d = json.loads(raw)
    except (urllib.error.URLError, OSError, ValueError) as e:
        out["detalhe"] = "fora do ar ou ilegível (%s)" % e.__class__.__name__
        return out
    topo = d if isinstance(d, dict) else {}
    for k in ("ok", "science_ready"):
        if k in topo:
            out[k] = topo[k] is True
    cod = topo.get("code")
    if isinstance(cod, str) and cod:
        out["codigo"] = cod if re.fullmatch(r"[A-Za-z0-9_.:-]{1,80}", cod) else "código fora do formato"
    cv, dep = _procurar_chave(d, "canonical_version"), _procurar_chave(d, "deployment_id")
    out["versao"] = cv if isinstance(cv, str) and re.fullmatch(r"v\d{3,4}", cv, re.ASCII) else None
    out["deployment_id"] = dep if isinstance(dep, str) and re.fullmatch(r"[A-Za-z0-9_.:-]{1,80}", dep) else None
    det = "HTTP %s" % out["http"]
    if (cv is not None and out["versao"] is None) or (dep is not None and out["deployment_id"] is None):
        det += ", versão ou deployment fora do formato"
    if out["ok"] is False or out["science_ready"] is False:
        det += ", a Bancada RECUSA (código %s; ok=%s, science_ready=%s)" % (out["codigo"] or "não informado", out["ok"], out["science_ready"])
    out["detalhe"] = det
    return out


def bancada_ao_vivo(timeout=8):
    """(versao, deployment_id, detalhe) servidos em GET /api/contratos — só leitura, nunca POST, nunca /api/estado."""
    lida = bancada_ao_vivo_lida(timeout)
    return lida["versao"], lida["deployment_id"], lida["detalhe"]


_IDENTIDADE_DA_APLICACAO = ("stamp", "script_sha256", "versao_alvo", "veredito", "modo", "producao", "sandbox", "manifesto_novo")
_VARIAM_ENTRE_AS_COPIAS = ("aplicacao", "fim_utc", "recusa")


def _aplicacao_do_ciclo_e_a_de_producao(c, v, res):
    """[14/12/2026, claude-site-custodia; sugestão do Codex da Interface (001 e 002_CODEX.md) e a revisão independente] (problemas, notas) sobre
    o recibo de APLICAÇÃO guardado no ciclo contra o recibo de produção mais novo da versão. As duas cópias não são iguais byte a byte: nos 20
    pares em disco (v392 a v415) variam a lista aplicacao.conferencia_pos_troca, o fim_utc e a chave recusa (nula, só no ciclo). A identidade
    que tem de ser a mesma, e estar presente nas duas, é o carimbo, o script, o alvo, o veredito, o modo, producao, sandbox e o manifesto novo.
    Recibo no ciclo sem o original de produção é problema. O que diferir fora desse esquema é NOTA (dita no detalhe, não reprova): outra chave
    do topo, outra chave dentro de aplicacao, ou a lista de conferências da produção não ser o começo da do ciclo. Sem recibo de aplicação
    resolvido no ciclo, nada a comparar (a falta dele já é dita na parte dos três recibos). Falha de leitura sobe (visível)."""
    ap = (res or {}).get("aplicacao")
    if not ap:
        return [], []
    rec = sorted(glob.glob(str(c.BU / "estado" / "sincronizacao" / ("RECIBO_SINCRONIZACAO_%s_*.json" % v))))
    if not rec:
        return ["há recibo de aplicação no ciclo (%s), mas falta o original de produção em estado\\sincronizacao" % ap.get("rel")], []
    a, b = util.ler_json(ap["caminho"]), util.ler_json(rec[-1])
    if not isinstance(a, dict) or not isinstance(b, dict):
        return ["o recibo de aplicação do ciclo ou o de produção não é um objeto JSON"], []
    nomes = "do ciclo (%s) e o de produção (%s)" % (ap.get("rel"), os.path.basename(rec[-1]))
    sem = [k for k in _IDENTIDADE_DA_APLICACAO if a.get(k) is None or b.get(k) is None]
    dif = [k for k in _IDENTIDADE_DA_APLICACAO if k not in sem and a.get(k) != b.get(k)]
    prob = []
    if sem:
        prob.append("no recibo de aplicação %s falta %s" % (nomes, ", ".join(sem)))
    if dif:
        prob.append("o recibo de aplicação %s NÃO são da mesma aplicação: diferem em %s" % (nomes, ", ".join(dif)))
    def limpo(k):
        return re.sub(r"[^\x20-\x7e]", "?", str(k))[:40]

    outros = sorted(limpo(k) for k in set(a) | set(b) if k not in _IDENTIDADE_DA_APLICACAO and k not in _VARIAM_ENTRE_AS_COPIAS and a.get(k) != b.get(k))
    aa, ab = a.get("aplicacao"), b.get("aplicacao")
    if isinstance(aa, dict) and isinstance(ab, dict):
        outros += sorted("aplicacao." + limpo(k) for k in set(aa) | set(ab) if k != "conferencia_pos_troca" and aa.get(k) != ab.get(k))
        la, lb = aa.get("conferencia_pos_troca"), ab.get("conferencia_pos_troca")
        if (la is not None or lb is not None) and not (isinstance(la, list) and isinstance(lb, list) and la[:len(lb)] == lb):
            outros.append("aplicacao.conferencia_pos_troca (a da produção não é o começo da do ciclo)")
    elif aa != ab:
        outros.append("aplicacao")
    notas = ["fora do esquema conhecido, as duas cópias do recibo de aplicação diferem em %s" % ", ".join(outros[:12])] if outros else []
    return prob, notas


def _ja_b1(ctx):
    from . import fatos as F
    from .espelho_pares import _bn_dispensado
    v = ctx.versao
    if _bn_dispensado(ctx.c, v):
        # AO LADO (26/11/2026, claude-site-custodia; achado TX-11 e o crítico da verificação dirigida): na v415 o B(n) foi ADIADO pela ordem do
        # operador («a bancada passa para a v415 depois da custodia») e rodou depois (adendo 01 da gerência, pinado por decisão); com os três recibos
        # resolvidos, confere-se a Bancada de verdade. Sem eles, o caminho de antes, intacto.
        _res0, _prob0 = F.recibos_bn_resolvidos(ctx.c, v, F._elo_com_adendo(ctx.c, v, ctx.handoff))
        if _prob0 or not _res0 or not list((ctx.c.G1 / "decisoes").glob("ADENDO_HANDOFF_%s_[0-9][0-9].json" % v)):
            return superado_rel("o B(n) de %s foi dispensado pelo operador (decisoes\\BN_DISPENSADO_%s.json): não há Bancada da versão a conferir" % (v, v))
    rec_ok, rec_det = _pernas_do_selo(ctx)["Bancada Um (recibo de sincronização)"]
    res, prob = F.recibos_bn_resolvidos(ctx.c, v, None)
    # AO LADO (14/12/2026, claude-site-custodia; sugestões do Codex da Interface no canal da Bancada, 001 e 002_CODEX.md, e a revisão
    # independente): (1) a leitura ao vivo separa o HTTP, a prontidão e a versão: resposta com ok ou science_ready que não seja True não é
    # Bancada servindo, mesmo que traga a versão, e o código da recusa aparece no detalhe; (2) o «já serve versão posterior» só vale com a
    # Bancada pronta; (3) o recibo de aplicação do ciclo tem de ser o da MESMA aplicação que o recibo de produção, e só é lido depois do
    # teste da versão posterior (um recibo ilegível não para a leitura de versão histórica já superada).
    viva = bancada_ao_vivo_lida()
    cv, dep, det = viva["versao"], viva["deployment_id"], viva["detalhe"]
    pronta = viva["ok"] is not False and viva["science_ready"] is not False
    ao_vivo = (cv == v) and pronta
    if not ctx.corrente and cv and pronta and util.versao_num(str(cv)) > ctx.n:
        return superado("a Bancada já serve a %s (posterior a %s)" % (cv, v))
    prob_ap, notas_ap = _aplicacao_do_ciclo_e_a_de_producao(ctx.c, v, res)
    prob = list(prob) + prob_ap
    partes = ["recibo de produção: %s" % rec_det, "três recibos do B(n): %s" % ("ok" if not prob else "; ".join(prob)),
              "ao vivo: %s, versão %s, deployment %s" % (det, cv, dep)] + notas_ap
    if rec_ok and not prob and ao_vivo:
        return aplicado("Bancada na %s — %s" % (v, " | ".join(partes)))
    return operador("a Bancada não está inteira na %s — %s. O B(n) é da gerência, na cadeia (ordem do operador de 20/11: «a gerência já estava "
                    "corrigindo a bancada»); a custódia não liga, não para e não aplica" % (v, " | ".join(partes)))


def passos_app_e_bancada(ctx):
    return [
        Passo("A1", 5, "app: o pedido ao dono do app (uma vez; a instalação se confere no C21)", _ja_a1, aplicar=_ap_a1, externo=True, fase="B",
              escreve="work\\custodia_vNNN_<data>\\app\\PEDIDO_APP_vNNN.{md,json}; um evento no quadro do programa ou a fila do Codex do app"),
        Passo("B1", 6, "Bancada: conferir a versão servida e os três recibos do B(n) (só leitura)", _ja_b1, aplicar=None, fase="B", rede=True,
              escreve="(só leitura: GET /api/contratos)"),
    ]


def passos(ctx):
    from . import memorias
    return [
        Passo("C19", 4, "Nós vivo e quadro do organismo (a medida final)", _ja_c19, aplicar=_ap_c19, fase="B", rede=True,
              escreve="NOS_VIVO\\nos_vivo.sqlite3, organismo\\ESTADO_DO_ORGANISMO.{md,json}"),
        Passo("C20", 4, "pernas que o selo já puxa: Bancada Um, ACTIVE.json, memória científica (só conferir)", _ja_c20, aplicar=_ap_c20, fase="B", escreve="(só leitura)"),
        Passo("C21", 4, "app: a release instalada contra a versão (só conferir; construir é do operador)", _ja_c21, aplicar=None, fase="B", escreve="(só leitura)"),
        memorias.passo_c17c(ctx),
    ]
