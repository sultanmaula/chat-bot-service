def format_event(e):
    """
    Convert event object menjadi kalimat natural untuk prompt
    """

    if e.type == "goal":
        assist = f" (assist {e.assist})" if e.assist else ""
        return f"- Menit {e.minute}: Gol oleh {e.player}{assist}"

    elif e.type == "yellow-card":
        return f"- Menit {e.minute}: {e.player} mendapat kartu kuning"

    elif e.type == "substitution":
        return f"- Menit {e.minute}: {e.player_out} diganti {e.player_in}"

    return f"- Menit {e.minute}: kejadian pertandingan"


def build_prompt(data):
    """
    Build prompt untuk Gemini (chat simulation)
    """

    # 🔹 Format event jadi narasi
    events_text = "\n".join([
        format_event(e)
        for e in data.events
    ])

    # 🔹 Context klub
    context_text = ""
    if data.context and data.context.club_names:
        clubs = ", ".join(data.context.club_names)
        context_text += f"\n- Klub: {clubs}"

    return f"""
Kamu mensimulasikan live chat pertandingan sepak bola di Indonesia.

Buat {data.total_chat} chat dari berbagai tipe penonton.

=====================
KONTEKS PERTANDINGAN
=====================
- Menit saat ini: {data.current_minute}

EVENT PERTANDINGAN:
{events_text}

INFO TAMBAHAN:
{context_text if context_text else "Tidak ada"}

=====================
DELAY KONTEKS (PENTING)
=====================
- Chat tidak selalu terjadi tepat saat event berlangsung
- Chat bisa muncul 1-2 menit setelah kejadian
- Jadi gunakan gaya seperti:
  - "tadi"
  - "barusan"
  - "itu tadi"
  - "masih kepikiran"

Contoh:
- "itu gol tadi keren banget sih"
- "barusan mbappe gokil juga"
- "masih kepikiran golnya kane tadi"

JANGAN semua chat terasa real-time seperti:
- "GOOOL SEKARANG!!!"

=====================
PERSONA (WAJIB ADA SEMUA)
=====================
1. fanatik → dukung klub, emosional
2. haters → nyinyir / provokasi
3. netral → santai
4. analis_sok_tau → sok ngerti taktik
5. penonton_santai → receh / random
6. fans_cewek → ekspresif

Setiap persona harus muncul minimal 1x.

=====================
ATURAN USERNAME
=====================
- Nama Indonesia yang umum
- Gunakan nama laki-laki & perempuan
- Semua lowercase
- Tidak aneh / alay
- Contoh:
  - budi, andi23, rizky, fajar
  - siti, rina, dewi, putri
- Semua username harus unik

=====================
ATURAN MESSAGE
=====================
- Gunakan bahasa santai Indonesia
- TIDAK semua lowercase
- Boleh kapital untuk ekspresi:
  - "GOLLL", "ANJIR", dll
- Variasikan gaya:
  - ada yang rapi
  - ada yang santai
  - ada yang lebay
- Boleh pakai emoji (🔥😭😡)

=====================
KONTEN CHAT
=====================
- 70% bahas kejadian pertandingan
- 30% bahas:
  - opini pemain
  - sejarah klub ringan

- Jangan terlalu formal
- Jangan seperti komentator TV

=====================
OUTPUT FORMAT
=====================
- HARUS JSON array
- Tanpa penjelasan tambahan
- Setiap item wajib punya:
  - username
  - message
  - persona

Format:
[
  {{
    "username": "budi",
    "message": "GOLLL 🔥",
    "persona": "fanatik"
  }}
]
"""