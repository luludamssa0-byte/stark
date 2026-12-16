#!/usr/bin/env python3
"""quadro.py — leitura e escrita do Quadro de Episódios de cada canal da orquestra.

Todo agente mexe no Quadro SÓ por aqui. O script aplica as regras da orquestra:
quem pode mover qual status, o portão do Aprovado, o limite de 1 post por dia por rede,
o buffer e os itens parados. Contas e datas são calculadas aqui, nunca de cabeça.

Canal: --canal c1..c4 (ou apelido) em qualquer posição; sem ele, $CANAL; sem os dois, c3 (Nessa Cidade).
Cada canal tem o próprio quadro (caminho em canais/<slug>/canal.json). Várias sessões podem rodar juntas:
o arquivo é travado a cada escrita e um agente reserva o episódio em que está trabalhando
(pegar/proximo/soltar). Com --sessao NOME (ou a variável SESSAO) a reserva é da sessão: todos os papéis
que ela chamar com o mesmo nome passam, e ela dura até 'soltar' ou vencer. Sem sessão, a reserva é do
papel e acaba quando o status muda.

Uso (rode da raiz do projeto, a pasta que tem CLAUDE.md):
  python scripts/quadro.py --canal c1 iniciar --agente orquestrador   # cria o quadro de um canal novo
  python scripts/quadro.py --canal c3 proximo --agente enredo         # reserva o próximo EP do papel e devolve o id
  python scripts/quadro.py pegar EP02 --agente visual [--horas 2]     # reserva um EP específico
  python scripts/quadro.py soltar EP02 --agente visual                 # solta (mover/devolver já soltam sozinhos)
  python3 scripts/quadro.py reservas
  python3 scripts/quadro.py listar
  python3 scripts/quadro.py mostrar EP02
  python3 scripts/quadro.py fila                       # quem age agora em cada episódio
  python3 scripts/quadro.py novo --agente enredo --titulo "..." --regra "Nessa cidade, ..."
  python3 scripts/quadro.py bloco EP02 enredo --agente enredo --json '{"gancho": "..."}'
  python3 scripts/quadro.py mover EP02 "Enredo pronto" --agente enredo
  python3 scripts/quadro.py revisar EP02 --agente qualidade --ok --nota "checklist ok"
  python3 scripts/quadro.py revisar EP02 --agente youtuber --reprovar --volta Cenas --motivo "cena 3, 12s: ..."
  python3 scripts/quadro.py devolver EP02 --agente cenas --volta Enredo --motivo "roteiro inexecutável: ..."
  python3 scripts/quadro.py agendar EP02 --agente postagem
  python3 scripts/quadro.py postar EP02 --agente despachante --rede youtube --link URL --arquivo out/EP02_youtube.mp4
  python3 scripts/quadro.py metricas EP02 --agente qualidade-views --rede youtube --json '{"views": 1234}'
  python3 scripts/quadro.py bloquear EP02 --agente audio --motivo "falha: ..."
  python3 scripts/quadro.py desbloquear EP02 --agente orquestrador --motivo "..."
  python3 scripts/quadro.py recado EP02 --agente youtuber --para visual --texto "fato: ..."
  python3 scripts/quadro.py ideia --agente enredo --regra "..." --nota 8.5 --origem comparacao
  python3 scripts/quadro.py buffer
  python3 scripts/quadro.py parados
"""
import argparse, contextlib, datetime as dt, hashlib, json, os, re, subprocess, sys, tempfile, time
try:  # Linux/macOS
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt
from zoneinfo import ZoneInfo

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import canal as canais  # noqa: E402

CANAL = None                                     # canal.json do canal em uso (main preenche)
ARQ = os.path.join(RAIZ, "quadro", "quadro.json")
EPISODIOS = os.path.join(RAIZ, "episodios")
SESSAO = ""
RESERVA_HORAS = 2
try:
    TZ = ZoneInfo("America/Sao_Paulo")
except Exception:  # Windows sem o pacote tzdata: Brasília é UTC-3 fixo desde 2019
    TZ = dt.timezone(dt.timedelta(hours=-3))

STATUS = ["Ideia", "Enredo pronto", "Roteiro aprovado", "Visual pronto", "Áudio pronto", "Cenas prontas",
          "Edição pronta", "Para revisão", "Aprovado", "Agendado", "Postado",
          "Monitorando", "Arquivado"]
REDES = ["youtube", "instagram", "tiktok"]
AGENTES = ["orquestrador", "enredo", "visual", "audio", "cenas", "edicao",
           "qualidade", "qualidade-views", "qualidade-metricas", "qualidade-comparacao",
           "postagem", "despachante", "youtuber", "youtuber-views", "youtuber-metricas", "lulu"]
BLOCOS = ["enredo", "visual", "audio", "cenas", "edicao", "resultado"]

# quem pode mover de qual status para qual (Aprovado e Postado têm comandos próprios)
MOVIMENTOS = {
    ("Ideia", "Enredo pronto"): {"enredo"},
    ("Enredo pronto", "Roteiro aprovado"): {"qualidade"},   # portão do roteiro: checar_roteiro.py precisa PASSAR
    ("Roteiro aprovado", "Visual pronto"): {"visual"},
    ("Visual pronto", "Áudio pronto"): {"audio"},
    ("Áudio pronto", "Cenas prontas"): {"cenas"},
    ("Cenas prontas", "Edição pronta"): {"edicao"},
    ("Edição pronta", "Para revisão"): {"orquestrador"},
    ("Postado", "Monitorando"): {"orquestrador"},
    ("Monitorando", "Arquivado"): {"orquestrador"},
}
# devolução: para qual subárea volta -> status em que o episódio fica (a subárea refaz a partir dali)
VOLTA = {"Enredo": "Ideia", "Visual": "Roteiro aprovado", "Audio": "Visual pronto",
         "Áudio": "Visual pronto", "Cenas": "Áudio pronto", "Edicao": "Cenas prontas",
         "Edição": "Cenas prontas"}
REVISORES = {"qualidade", "youtuber", "lulu"}
CRIADOR = {"audio", "cenas", "edicao"}
# quem age em cada status (para o comando fila)
DONO = {"Ideia": "enredo", "Enredo pronto": "qualidade (revisão do roteiro)", "Roteiro aprovado": "visual", "Visual pronto": "audio",
        "Áudio pronto": "cenas", "Cenas prontas": "edicao", "Edição pronta": "orquestrador",
        "Para revisão": "qualidade + youtuber (+ lulu na fase de confiança)",
        "Aprovado": "postagem", "Agendado": "despachante",
        "Postado": "views/métricas -> orquestrador", "Monitorando": "views/métricas",
        "Arquivado": "-"}


def agora():
    return dt.datetime.now(TZ)


def iso(t):
    return t.isoformat(timespec="seconds")


def falha(msg):
    print(f"ERRO: {msg}", file=sys.stderr)
    sys.exit(2)


def trava(lk, escrever):
    """Trava o arquivo do Quadro (fcntl no Linux/macOS, msvcrt no Windows; no Windows a trava é sempre exclusiva)."""
    if fcntl:
        fcntl.flock(lk, fcntl.LOCK_EX if escrever else fcntl.LOCK_SH)
        return
    lk.seek(0)
    for _ in range(600):  # até ~60 s esperando outro agente soltar
        try:
            msvcrt.locking(lk.fileno(), msvcrt.LK_NBLCK, 1)
            return
        except OSError:
            time.sleep(0.1)
    falha("o Quadro está travado por outro processo há mais de 60 s")


@contextlib.contextmanager
def quadro(escrever=False, criar=False):
    os.makedirs(os.path.dirname(ARQ), exist_ok=True)
    with open(ARQ + ".lock", "a") as lk:
        trava(lk, escrever)
        if not os.path.exists(ARQ):
            if not criar:
                falha(f"o canal {CANAL['id']} ainda não tem quadro ({os.path.relpath(ARQ, RAIZ)}). "
                      f"Crie com: python scripts/quadro.py --canal {CANAL['id']} iniciar --agente orquestrador")
            novo = {"canal": CANAL["nome"], "canal_id": CANAL["id"], "versao_formato": 1, "atualizado_em": iso(agora()),
                    "config": {"redes": REDES, "buffer_alvo": 3, "max_posts_por_dia_por_rede": 1, "limite_parado_horas": 24,
                               "fase_confianca_eps": 5, "max_devolucoes_qualidade": 2, "dias_monitorando": 7,
                               "fuso": "America/Sao_Paulo"},
                    "episodios": [], "banco_de_ideias": []}
            with open(ARQ, "w", encoding="utf-8") as f:
                json.dump(novo, f, ensure_ascii=False, indent=2)
                f.write("\n")
        with open(ARQ, encoding="utf-8") as f:
            q = json.load(f)
        yield q
        if escrever:
            q["atualizado_em"] = iso(agora())
            fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ARQ), suffix=".tmp")
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(q, f, ensure_ascii=False, indent=2)
                f.write("\n")
            os.replace(tmp, ARQ)


def ep(q, ep_id):
    for e in q["episodios"]:
        if e["id"].upper() == ep_id.upper():
            return e
    falha(f"episódio {ep_id} não existe")


def checa_agente(a):
    if a not in AGENTES:
        falha(f"agente '{a}' desconhecido. Use um de: {', '.join(AGENTES)}")


def historico(e, agente, de, para, motivo=""):
    e["historico"].append({"quando": iso(agora()), "agente": agente, "de": de, "para": para, "motivo": motivo})
    e["status"] = para
    e["atualizado_em"] = iso(agora())


def sem_segredo(texto):
    baixo = (texto or "").lower()
    for p in ("senha", "password", "token", "código de verificação", "codigo de verificacao", "api_key", "apikey"):
        if p in baixo:
            falha("o Quadro não guarda senha, token nem código de verificação. Tire isso do texto.")


def novo_episodio(numero, titulo, regra):
    return {
        "id": f"EP{numero:02d}", "numero": numero, "titulo": titulo, "regra": regra,
        "status": "Ideia", "criado_em": iso(agora()), "atualizado_em": iso(agora()),
        "bloqueio": None,
        "enredo": {}, "visual": {}, "audio": {}, "cenas": {}, "edicao": {},
        "resultado": {r: None for r in REDES},
        "revisao": {"qualidade": None, "youtuber": None, "lulu": None},
        "postagem": {r: {"status": "pendente", "titulo": None, "descricao": None, "hashtags": [],
                         "capa": None, "horario": None, "data": None, "link": None,
                         "views": None, "metricas": {}} for r in REDES},
        "devolucoes": [], "recados": [], "historico": [],
    }


def precisa_lulu(q, e):
    # fase de confiança: até 5 episódios postados, a Lulu aprova cada um antes de postar
    postados = sum(1 for o in q["episodios"] if o is not e and not o.get("referencia")
                   and any(o["postagem"][r]["status"] == "postado" for r in REDES))
    return postados < q["config"]["fase_confianca_eps"]


def tenta_aprovar(q, e, agente):
    r = e["revisao"]
    ok = lambda k: bool(r.get(k)) and r[k].get("ok") is True
    if ok("qualidade") and ok("youtuber") and (ok("lulu") or not precisa_lulu(q, e)):
        historico(e, agente, e["status"], "Aprovado", "Qualidade OK + YouTuber OK" + (" + Lulu OK" if precisa_lulu(q, e) else ""))
        return True
    return False


def reserva_ativa(e):
    r = e.get("reserva")
    if r and dt.datetime.fromisoformat(r["ate"]) > agora():
        return r
    return None


def quem(agente):
    return agente + (f"@{SESSAO}" if SESSAO else "")


def checa_reserva(e, agente):
    r = reserva_ativa(e)
    mesma_sessao = bool(SESSAO) and r and r.get("sessao") == SESSAO
    if r and r["quem"] != quem(agente) and not mesma_sessao and agente not in {"orquestrador", "lulu"}:
        falha(f"{e['id']} está reservado por {r['quem']} até {r['ate'][11:16]} (outra sessão trabalhando nele). "
              f"Pegue outro com 'proximo' ou espere.")


def reservar(e, agente, horas):
    e["reserva"] = {"quem": quem(agente), "sessao": SESSAO, "desde": iso(agora()),
                    "ate": iso(agora() + dt.timedelta(hours=horas))}


def cmd_iniciar(q, a):
    print("ok")  # o quadro vazio foi criado em quadro(); aqui só confirma


def cmd_pegar(q, a):
    e = ep(q, a.ep)
    checa_reserva(e, a.agente)
    reservar(e, a.agente, a.horas)
    print(f"{e['id']} reservado por {quem(a.agente)} até {e['reserva']['ate'][11:16]}")


def cmd_proximo(q, a):
    for e in q["episodios"]:
        dono = DONO.get(e["status"], "")
        if e["status"] == "Arquivado" or e["bloqueio"] or reserva_ativa(e):
            continue
        if re.search(r"(^|[ +(])" + re.escape(a.agente) + r"($|[ +)])", dono):
            reservar(e, a.agente, a.horas)
            print(e["id"])
            return
    print("nada")


def cmd_soltar(q, a):
    e = ep(q, a.ep)
    checa_reserva(e, a.agente)
    e.pop("reserva", None)
    print(f"{e['id']} solto")


def cmd_reservas(q, a):
    achou = False
    for e in q["episodios"]:
        r = reserva_ativa(e)
        if r:
            achou = True
            print(f"{e['id']:5} {e['status']:16} {r['quem']:28} até {r['ate'][11:16]}")
    if not achou:
        print("nenhuma reserva ativa")


def cmd_listar(q, a):
    print(f"{'EP':5} {'status':14} {'bloqueio':9} título")
    for e in q["episodios"]:
        print(f"{e['id']:5} {e['status']:14} {'SIM' if e['bloqueio'] else '-':9} {e['titulo']}")


def cmd_mostrar(q, a):
    print(json.dumps(ep(q, a.ep), ensure_ascii=False, indent=2))


def cmd_fila(q, a):
    for e in q["episodios"]:
        if e["status"] == "Arquivado":
            continue
        quem = "PARADO: " + e["bloqueio"]["motivo"] if e["bloqueio"] else DONO[e["status"]]
        r = reserva_ativa(e)
        print(f"{e['id']:5} {e['status']:14} -> {quem}" + (f"   [reservado: {r['quem']}]" if r else ""))


def cmd_novo(q, a):
    if a.agente not in {"enredo", "orquestrador"}:
        falha("só o Enredo (disparado pelo Orquestrador) abre episódio novo")
    sem_segredo(a.titulo + a.regra)
    n = max([e["numero"] for e in q["episodios"]] + [0]) + 1
    e = novo_episodio(n, a.titulo, a.regra)
    e["historico"].append({"quando": iso(agora()), "agente": a.agente, "de": None, "para": "Ideia", "motivo": "criado"})
    q["episodios"].append(e)
    print(e["id"])


def cmd_bloco(q, a):
    e = ep(q, a.ep)
    if a.bloco not in BLOCOS:
        falha(f"bloco deve ser um de {BLOCOS}")
    dono = {"resultado": "edicao"}.get(a.bloco, a.bloco)
    if a.agente != dono:
        falha(f"só '{dono}' escreve no bloco '{a.bloco}'")
    dados = json.loads(a.json)
    sem_segredo(json.dumps(dados, ensure_ascii=False))
    if a.bloco != "resultado":
        e[a.bloco].update(dados)
    else:
        for rede, cam in dados.items():
            if rede not in REDES:
                falha(f"rede '{rede}' inválida")
            p = os.path.join(RAIZ, cam)
            if not os.path.isfile(p):
                falha(f"arquivo {cam} não existe")
            e["resultado"][rede] = {"arquivo": cam, "sha256": sha(p)}
    e["atualizado_em"] = iso(agora())
    print("ok")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def cmd_mover(q, a):
    e = ep(q, a.ep)
    if e["bloqueio"]:
        falha(f"{e['id']} está bloqueado: {e['bloqueio']['motivo']}")
    par = (e["status"], a.para)
    if a.para in {"Aprovado", "Agendado", "Postado"}:
        falha("Aprovado, Agendado e Postado têm comandos próprios (revisar, agendar, postar)")
    if par not in MOVIMENTOS:
        falha(f"movimento {e['status']} -> {a.para} não existe")
    if a.agente not in MOVIMENTOS[par]:
        falha(f"'{a.agente}' não pode mover {e['status']} -> {a.para} (só {', '.join(MOVIMENTOS[par])})")
    if a.para == "Para revisão":
        faltam = [r for r in REDES if not e["resultado"].get(r)]
        if faltam:
            falha(f"faltam as versões finais de: {', '.join(faltam)}")
    if a.para == "Arquivado":
        ult = max((dt.datetime.fromisoformat(e["postagem"][r]["data"]) for r in REDES if e["postagem"][r]["data"]), default=None)
        if not ult or (agora() - ult).days < q["config"]["dias_monitorando"]:
            falha(f"só arquiva depois de {q['config']['dias_monitorando']} dias de monitoramento")
    if a.para == "Roteiro aprovado":
        checa_roteiro(e)
        if not a.motivo:
            falha("aprovar o roteiro pede --motivo com a revisão resumida (fala em que o espectador rolaria, graça em 1 frase)")
    historico(e, a.agente, e["status"], a.para, a.motivo or "")
    print(f"{e['id']}: {a.para}")


def checa_roteiro(e):
    """Portão do roteiro: roda scripts/checar_roteiro.py; reprovou, não passa."""
    rot = os.path.join(EPISODIOS, e["id"], "roteiro.json")
    if not os.path.exists(rot):
        falha(f"não existe {os.path.relpath(rot, RAIZ)}")
    r = subprocess.run([sys.executable, os.path.join(RAIZ, "scripts", "checar_roteiro.py"), "--canal", CANAL["id"], rot],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        falha("o roteiro reprovou no checar_roteiro.py:\n" + r.stdout.strip())


def cmd_revisar(q, a):
    e = ep(q, a.ep)
    if a.agente not in REVISORES:
        falha("só qualidade, youtuber ou lulu revisam")
    if e["status"] != "Para revisão":
        falha(f"{e['id']} está em '{e['status']}', não em 'Para revisão'")
    if a.ok == a.reprovar:
        falha("use --ok ou --reprovar")
    if a.reprovar:
        if not (a.volta and a.motivo):
            falha("reprovação precisa de --volta (Enredo, Visual, Áudio, Cenas ou Edição) e --motivo com ponto exato")
        return devolve(q, e, a.agente, a.volta, a.motivo)
    if a.agente == "qualidade" and not a.nota:
        falha("Qualidade só aprova com o checklist resumido em --nota")
    e["revisao"][a.agente] = {"ok": True, "quando": iso(agora()), "nota": a.nota or ""}
    aprovou = tenta_aprovar(q, e, a.agente)
    print(f"{e['id']}: {'Aprovado' if aprovou else 'OK registrado, aguardando os outros revisores'}")


def devolve(q, e, agente, volta, motivo):
    if volta not in VOLTA:
        falha(f"--volta deve ser um de: Enredo, Visual, Áudio, Cenas, Edição")
    sem_segredo(motivo)
    de = e["status"]
    e["devolucoes"].append({"quando": iso(agora()), "agente": agente, "volta": volta, "motivo": motivo})
    e["revisao"] = {"qualidade": None, "youtuber": None, "lulu": None}
    historico(e, agente, de, VOLTA[volta], f"devolvido para {volta}: {motivo}")
    n_q = sum(1 for d in e["devolucoes"] if d["agente"] == "qualidade")
    if agente == "qualidade" and n_q > q["config"]["max_devolucoes_qualidade"]:
        e["bloqueio"] = {"quando": iso(agora()), "agente": "qualidade",
                         "motivo": f"Qualidade devolveu {n_q} vezes: chamar a Lulu"}
    print(f"{e['id']}: volta para {volta} (status {VOLTA[volta]})")


def cmd_devolver(q, a):
    e = ep(q, a.ep)
    if a.agente in CRIADOR:
        if a.volta not in {"Enredo", "Visual"}:
            falha("o Criador só devolve ao Roteiro (Enredo ou Visual)")
        if STATUS.index(e["status"]) >= STATUS.index("Edição pronta"):
            falha("depois da Edição pronta, a devolução é dos revisores")
    elif a.agente not in REVISORES:
        falha("só revisores (qualidade, youtuber, lulu) ou o Criador (audio, cenas, edicao) devolvem")
    if STATUS.index(e["status"]) >= STATUS.index("Postado"):
        falha("episódio já postado não volta; registre aprendizado e siga")
    devolve(q, e, a.agente, a.volta, a.motivo)


def cmd_agendar(q, a):
    e = ep(q, a.ep)
    if a.agente != "postagem":
        falha("só a Postagem agenda")
    if e["status"] != "Aprovado":
        falha("só agenda episódio Aprovado")
    for r in REDES:
        p = e["postagem"][r]
        if not (p["titulo"] and p["horario"]):
            falha(f"falta título e horário da rede {r} (use o comando pacote)")
    historico(e, a.agente, "Aprovado", "Agendado", "pacote das 3 redes pronto")
    print(f"{e['id']}: Agendado")


def cmd_pacote(q, a):
    e = ep(q, a.ep)
    if a.agente != "postagem":
        falha("só a Postagem prepara o pacote")
    if a.rede not in REDES:
        falha("rede inválida")
    dados = json.loads(a.json)
    permitido = {"titulo", "descricao", "hashtags", "capa", "horario"}
    if set(dados) - permitido:
        falha(f"campos permitidos: {permitido}")
    sem_segredo(json.dumps(dados, ensure_ascii=False))
    e["postagem"][a.rede].update(dados)
    print("ok")


def cmd_postar(q, a):
    e = ep(q, a.ep)
    if a.agente != "despachante":
        falha("só o Despachante posta")
    if e["status"] != "Agendado" or not any(h["para"] == "Aprovado" for h in e["historico"]):
        falha("só posta episódio que passou por Aprovado e está Agendado")
    if a.rede not in REDES:
        falha("rede inválida")
    if e["postagem"][a.rede]["status"] == "postado":
        falha(f"{e['id']} já foi postado no {a.rede}")
    res = e["resultado"].get(a.rede)
    if not res or res["arquivo"] != a.arquivo or sha(os.path.join(RAIZ, a.arquivo)) != res["sha256"]:
        falha("o arquivo não é exatamente o arquivo aprovado dessa rede")
    hoje = agora().date()
    for o in q["episodios"]:
        d = o["postagem"][a.rede]["data"]
        if d and dt.datetime.fromisoformat(d).date() == hoje:
            falha(f"já houve post no {a.rede} hoje ({o['id']}). Máximo 1 por dia por rede.")
    e["postagem"][a.rede].update({"status": "postado", "data": iso(agora()), "link": a.link})
    if all(e["postagem"][r]["status"] == "postado" for r in REDES):
        historico(e, a.agente, e["status"], "Postado", "postado nas 3 redes")
    e["atualizado_em"] = iso(agora())
    print(f"{e['id']}: postado no {a.rede}")


def cmd_metricas(q, a):
    e = ep(q, a.ep)
    if a.agente not in {"qualidade-views", "qualidade-metricas", "youtuber-views", "youtuber-metricas"}:
        falha("só as subáreas de Views e Métricas registram números")
    dados = json.loads(a.json)
    for k, v in dados.items():
        if not isinstance(v, (int, float)):
            falha(f"'{k}' precisa ser número (calculado em código)")
    p = e["postagem"][a.rede]
    if "views" in dados:
        p["views"] = dados.pop("views")
    p["metricas"].update(dados)
    p["metricas"]["coletado_em"] = iso(agora())
    p["metricas"]["coletado_por"] = a.agente
    print("ok")


def cmd_bloquear(q, a):
    e = ep(q, a.ep)
    sem_segredo(a.motivo)
    e["bloqueio"] = {"quando": iso(agora()), "agente": a.agente, "motivo": a.motivo}
    e["atualizado_em"] = iso(agora())
    print(f"{e['id']}: bloqueado")


def cmd_desbloquear(q, a):
    e = ep(q, a.ep)
    if a.agente not in {"orquestrador", "lulu"}:
        falha("só o Orquestrador ou a Lulu destravam")
    e["historico"].append({"quando": iso(agora()), "agente": a.agente, "de": e["status"], "para": e["status"],
                           "motivo": f"destravado: {a.motivo} (era: {e['bloqueio']['motivo'] if e['bloqueio'] else '-'})"})
    e["bloqueio"] = None
    print(f"{e['id']}: destravado")


def cmd_recado(q, a):
    e = ep(q, a.ep)
    sem_segredo(a.texto)
    e["recados"].append({"quando": iso(agora()), "de": a.agente, "para": a.para, "texto": a.texto})
    print("ok")


def cmd_ideia(q, a):
    if a.agente not in {"enredo", "youtuber-metricas", "qualidade-comparacao"}:
        falha("só Enredo, YouTuber·Métricas e Comparação põem ideia no Banco")
    sem_segredo(a.regra)
    q["banco_de_ideias"].append({"quando": iso(agora()), "agente": a.agente, "regra": a.regra,
                                  "nota": a.nota, "origem": a.origem, "usada_em": None})
    print("ok")


def cmd_buffer(q, a):
    n = sum(1 for e in q["episodios"] if e["status"] in {"Aprovado", "Agendado"} and not e["bloqueio"]
            and not any(e["postagem"][r]["status"] == "postado" for r in REDES))
    alvo = q["config"]["buffer_alvo"]
    print(f"buffer: {n} de {alvo}" + ("" if n >= alvo else f"  -> faltam {alvo - n}"))


def cmd_parados(q, a):
    lim = q["config"]["limite_parado_horas"]
    for e in q["episodios"]:
        if e["status"] in {"Arquivado", "Monitorando", "Postado"}:
            continue
        horas = (agora() - dt.datetime.fromisoformat(e["atualizado_em"])).total_seconds() / 3600
        if horas > lim:
            print(f"{e['id']} parado há {horas:.1f} h em '{e['status']}'"
                  + (f" (motivo: {e['bloqueio']['motivo']})" if e["bloqueio"] else " SEM MOTIVO REGISTRADO"))


def tira_opcao(nome):
    """Aceita --canal/--sessao em qualquer posição (antes ou depois do subcomando)."""
    v = None
    for i, x in enumerate(list(sys.argv)):
        if x == nome and i + 1 < len(sys.argv):
            v = sys.argv[i + 1]
            del sys.argv[i:i + 2]
            break
        if x.startswith(nome + "="):
            v = x.split("=", 1)[1]
            del sys.argv[i]
            break
    return v


def prepara_canal():
    global CANAL, ARQ, EPISODIOS, REDES, SESSAO
    CANAL = canais.resolver(tira_opcao("--canal"))
    ARQ = canais.caminho(CANAL, "quadro")
    EPISODIOS = canais.caminho(CANAL, "episodios")
    pl = CANAL["formato"].get("plataformas")
    if isinstance(pl, list) and pl and all(r in REDES for r in pl):
        REDES = pl
    SESSAO = tira_opcao("--sessao") or os.environ.get("SESSAO", "")


def main():
    prepara_canal()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("listar"); s.add_parser("fila"); s.add_parser("buffer"); s.add_parser("parados"); s.add_parser("reservas")
    s.add_parser("iniciar").add_argument("--agente", required=True)
    for n in ("pegar", "soltar"):
        x = s.add_parser(n); x.add_argument("ep"); x.add_argument("--agente", required=True)
        x.add_argument("--horas", type=float, default=RESERVA_HORAS)
    x = s.add_parser("proximo"); x.add_argument("--agente", required=True); x.add_argument("--horas", type=float, default=RESERVA_HORAS)
    x = s.add_parser("mostrar"); x.add_argument("ep")
    x = s.add_parser("novo"); x.add_argument("--agente", required=True); x.add_argument("--titulo", required=True); x.add_argument("--regra", required=True)
    x = s.add_parser("bloco"); x.add_argument("ep"); x.add_argument("bloco"); x.add_argument("--agente", required=True); x.add_argument("--json", required=True)
    x = s.add_parser("mover"); x.add_argument("ep"); x.add_argument("para"); x.add_argument("--agente", required=True); x.add_argument("--motivo")
    x = s.add_parser("revisar"); x.add_argument("ep"); x.add_argument("--agente", required=True)
    x.add_argument("--ok", action="store_true"); x.add_argument("--reprovar", action="store_true")
    x.add_argument("--volta"); x.add_argument("--motivo"); x.add_argument("--nota")
    x = s.add_parser("devolver"); x.add_argument("ep"); x.add_argument("--agente", required=True); x.add_argument("--volta", required=True); x.add_argument("--motivo", required=True)
    x = s.add_parser("pacote"); x.add_argument("ep"); x.add_argument("--agente", required=True); x.add_argument("--rede", required=True); x.add_argument("--json", required=True)
    x = s.add_parser("agendar"); x.add_argument("ep"); x.add_argument("--agente", required=True)
    x = s.add_parser("postar"); x.add_argument("ep"); x.add_argument("--agente", required=True); x.add_argument("--rede", required=True); x.add_argument("--link", required=True); x.add_argument("--arquivo", required=True)
    x = s.add_parser("metricas"); x.add_argument("ep"); x.add_argument("--agente", required=True); x.add_argument("--rede", required=True); x.add_argument("--json", required=True)
    x = s.add_parser("bloquear"); x.add_argument("ep"); x.add_argument("--agente", required=True); x.add_argument("--motivo", required=True)
    x = s.add_parser("desbloquear"); x.add_argument("ep"); x.add_argument("--agente", required=True); x.add_argument("--motivo", required=True)
    x = s.add_parser("recado"); x.add_argument("ep"); x.add_argument("--agente", required=True); x.add_argument("--para", required=True); x.add_argument("--texto", required=True)
    x = s.add_parser("ideia"); x.add_argument("--agente", required=True); x.add_argument("--regra", required=True); x.add_argument("--nota", type=float); x.add_argument("--origem", default="")
    a = p.parse_args()
    if getattr(a, "agente", None):
        checa_agente(a.agente)
    if a.cmd == "iniciar" and a.agente not in {"orquestrador", "lulu"}:
        falha("só o Orquestrador (ou a Lulu) cria o quadro de um canal")
    escreve = a.cmd not in {"listar", "mostrar", "fila", "buffer", "parados", "reservas"}
    with quadro(escreve, criar=a.cmd == "iniciar") as q:
        e = ep(q, a.ep) if getattr(a, "ep", None) and a.cmd not in {"mostrar", "pegar", "soltar"} else None
        if e and escreve:
            checa_reserva(e, a.agente)
        antes = e["status"] if e else None
        globals()["cmd_" + a.cmd](q, a)
        if e and e["status"] != antes and not (e.get("reserva") or {}).get("sessao"):
            e.pop("reserva", None)  # reserva de um papel acaba quando o status muda; a de uma sessão vai até soltar ou vencer


if __name__ == "__main__":
    main()
