# Registra os picos de ouvintes da Rádio Basílica de Nazaré (dia, semana, mês, ano e recorde).
# Roda no GitHub Actions (lendo a cada minuto, veja .github/workflows/picos.yml) e grava picos.json, que o app lê.
# Conta todo mundo que ouve pelo servidor da rádio: app, site da Basílica, RadiosNet e outros players.
import datetime
import json
import os
import urllib.request

STATS = "https://s05.w3bserver.com:20011/stats?json=1"
ARQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "picos.json")
BELEM = datetime.timezone(datetime.timedelta(hours=-3))
INTERVALO = 15 * 60  # o GitHub roda de 5 em 5 min, mas às vezes atrasa


def ler_servidor():
    req = urllib.request.Request(STATS, headers={"User-Agent": "Mozilla/5.0 (picos-radio-basilica)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def main():
    agora = datetime.datetime.now(BELEM)
    try:
        st = ler_servidor()
    except Exception as e:  # servidor fora do ar: não mexe em nada
        print("Servidor da rádio não respondeu:", e)
        return

    atual = int(st.get("currentlisteners", 0) or 0)
    pico_srv = int(st.get("peaklisteners", 0) or 0)
    no_ar = int(st.get("streamuptime", 0) or 0)

    try:
        with open(ARQ, encoding="utf-8") as f:
            d = json.load(f)
    except (FileNotFoundError, ValueError):
        d = {}

    # O servidor guarda o pico desde que a transmissão começou. Se esse pico subiu desde a última leitura
    # (ou a transmissão reiniciou agora há pouco), alguém entrou entre uma leitura e outra: usa esse valor.
    valor = atual
    ultimo_pico = int(d.get("picoServidor", -1))
    if pico_srv > ultimo_pico or no_ar < INTERVALO:
        valor = max(valor, pico_srv)
    d["picoServidor"] = pico_srv

    ano, semana, _ = agora.isocalendar()
    chaves = {
        "dia": agora.strftime("%Y-%m-%d"),
        "semana": f"{ano}-S{semana:02d}",
        "mes": agora.strftime("%Y-%m"),
        "ano": agora.strftime("%Y"),
        "recorde": "sempre",
    }
    quando = agora.strftime("%Y-%m-%dT%H:%M")
    for nome, chave in chaves.items():
        p = d.get(nome)
        if not p or p.get("chave") != chave:  # virou o dia/semana/mês/ano: começa de novo
            d[nome] = {"chave": chave, "pico": valor, "quando": quando}
        elif valor > p.get("pico", 0):
            p["pico"] = valor
            p["quando"] = quando

    # Histórico permanente: o pico de cada ano, de cada mês e de cada dia (dias: guarda os últimos 400)
    hist = d.setdefault("historico", {})
    for nome, periodo in (("anos", "ano"), ("meses", "mes"), ("dias", "dia")):
        tab = hist.setdefault(nome, {})
        atual_p = d[periodo]                       # o pico do período atual (já atualizado acima)
        e = tab.get(atual_p["chave"])
        if not e or atual_p["pico"] > e.get("pico", 0):
            tab[atual_p["chave"]] = {"pico": atual_p["pico"], "quando": atual_p["quando"]}
    dias = hist["dias"]
    for velho in sorted(dias)[:-400]:
        del dias[velho]

    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    print(f"Agora: {atual} | pico servidor: {pico_srv} | " +
          " · ".join(f"{k} {d[k]['pico']}" for k in ("dia", "semana", "mes", "ano", "recorde")))


if __name__ == "__main__":
    main()
