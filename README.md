# Chat Bot Service

Chat Bot Service adalah sebuah *microservice* berbasis **FastAPI** yang bertugas untuk mensimulasikan ruang wicara (live chat) pada pertandingan sepak bola di Indonesia yang realistis. Layanan ini menggunakan **Google Gemini API** (Generative AI) untuk memproduksi data chat dari berbagai *persona* penonton, lengkap dengan interaksi dan reaksi yang terhubung dengan event-event sepak bola secara langsung.

## Fitur Utama
1. **Simulasi Reaksi Live Match**: Memberikan respon obrolan selayaknya manusia berdasarkan event yang ditambahkan pada payload (gol, kartu kuning, pergantian pemain).
2. **Beragam Persona**: Men-generate chat dengan persona penonton yang bervariasi (`fanatik`, `haters`, `netral`, `analis_sok_tau`, `penonton_santai`, `fans_cewek`).
3. **Delay Konteks Logis**: Obrolan dirancang dengan jeda berpikir *(delay context)* agar tidak selalu terasa realtime dan terkesan lebih alami.
4. **Validasi Kuat**: Payload masuk dilindungi menggunakan `Pydantic` validation untuk menghindari limit request API dan serangan payload berlebih.

---

## 🛠️ Tech Stack
- **Python 3+**
- **FastAPI** (Web Framework)
- **Pydantic** (Schema & Validations)
- **Uvicorn** (ASGI Server)
- **Google GenAI** (Gemini AI SDK)

---

## ⚙️ Instalasi & Persiapan

1. **Clone repository ini** (jika standalone).
2. **Buat Virtual Environment** & Aktifkan:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Untuk Linux/Mac
   venv\Scripts\activate     # Untuk Windows
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Konfigurasi Environment**:
   Buat file `.env` di root folder dan tambahkan credentials berikut:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-1.5-flash # atau model gemini terbaru lainnya
   ```

---

## 🚀 Menjalankan Server

Untuk menjalankan service ini pada tahap _development_, gunakan perintah uvicorn:

```bash
uvicorn app.main:app --reload --port 8005
```

Service akan berjalan di `http://127.0.0.1:8005`. Anda juga dapat mengakses interactive API docs (Swagger UI) pada [http://127.0.0.1:8005/docs](http://127.0.0.1:8005/docs).

---

## 🔗 Endpoint API

### 1. Root / Health Check
- **Endpoint**: `GET /`
- **Response**:
  ```json
  {
    "message": "Chat Bot Service Running 🚀"
  }
  ```

### 2. Generate Chat
Menghasilkan simulasi komentar/chat sesuai menit bermain.

- **Endpoint**: `POST /generate-chat`
- **Request Body** (JSON / `ChatRequest`):
  
  | Field | Type | Description |
  | --- | --- | --- |
  | `match_id` | `integer` | ID Pertandingan. |
  | `current_minute` | `integer` | Menit pertandingan saat request dilakukan. |
  | `events` | `list` | Daftar event yang terjadi (Lihat format di bawah). |
  | `context` | `object` | (Opsional) Informasi tambahan, ex: tim yang tanding. |
  | `total_chat` | `integer` | Jumlah komentar yg ingin dibuat (Default: 20). |

  **Contoh Format `events` (Tipe-Tipe Event)**:
  - `goal`: membutuhkan `minute`, `type`, `player`, `assist`.
  - `yellow-card`: membutuhkan `minute`, `type`, `player`.
  - `substitution`: membutuhkan `minute`, `type`, `player_in`, `player_out`.

  **Contoh Payload Request:**
  ```json
  {
    "match_id": 2,
    "current_minute": 90,
    "events": [
      {
        "minute": 37,
        "type": "yellow-card",
        "player": "Aurélien Tchouaméni"
      },
      {
        "minute": 41,
        "type": "goal",
        "player": "L. Diaz",
        "assist": "S. Gnabry"
      },
      {
        "minute": 46,
        "type": "goal",
        "player": "H. Kane",
        "assist": "M. Olise"
      },
      {
        "minute": 62,
        "type": "substitution",
        "player_out": "D. Huijsen",
        "player_in": "Eder Militao"
      },
      {
        "minute": 62,
        "type": "substitution",
        "player_out": "T. Pitarch",
        "player_in": "J. Bellingham"
      },
      {
        "minute": 69,
        "type": "substitution",
        "player_out": "K. Laimer",
        "player_in": "A. Davies"
      },
      {
        "minute": 69,
        "type": "substitution",
        "player_out": "S. Gnabry",
        "player_in": "J. Musiala"
      },
      {
        "minute": 70,
        "type": "yellow-card",
        "player": "Jonathan Tah"
      },
      {
        "minute": 71,
        "type": "substitution",
        "player_out": "A. Guler",
        "player_in": "B. Diaz"
      },
      {
        "minute": 74,
        "type": "goal",
        "player": "K. Mbappe",
        "assist": "T. Alexander-Arnold"
      },
      {
        "minute": 77,
        "type": "yellow-card",
        "player": "Luis Díaz"
      },
      {
        "minute": 82,
        "type": "yellow-card",
        "player": "Manuel Neuer"
      },
      {
        "minute": 86,
        "type": "yellow-card",
        "player": "Jamal Musiala"
      },
      {
        "minute": 90,
        "type": "substitution",
        "player_out": "A. Pavlovic",
        "player_in": "L. Goretzka"
      },
      {
        "minute": 90,
        "type": "substitution",
        "player_out": "L. Diaz",
        "player_in": "T. Bischof"
      }
    ],
    "context": {
      "club_names": [
        "Real Madrid",
        "Bayern München"
      ],
      "lineup_home": {
        "coach": "Alvaro Arbeloa",
        "formation": "4-4-2",
        "players": [
          "A. Lunin",
          "T. Alexander-Arnold",
          "A. Rudiger",
          "D. Huijsen",
          "A. Carreras",
          "F. Valverde",
          "T. Pitarch",
          "A. Tchouameni",
          "A. Guler",
          "K. Mbappe",
          "Vinicius Junior"
        ],
        "substitutes": [
          "Fran",
          "D. Alaba",
          "D. Carvajal",
          "Eder Militao",
          "E. Camavinga",
          "F. Mastantuono",
          "D. Ceballos",
          "B. Diaz",
          "F. Garcia",
          "J. Bellingham",
          "R. Asencio",
          "G. Garcia"
        ]
      },
      "lineup_away": {
        "coach": "Vincent Kompany",
        "formation": "4-2-3-1",
        "players": [
          "M. Neuer",
          "J. Stanisic",
          "D. Upamecano",
          "J. Tah",
          "K. Laimer",
          "A. Pavlovic",
          "J. Kimmich",
          "M. Olise",
          "S. Gnabry",
          "L. Diaz",
          "H. Kane"
        ],
        "substitutes": [
          "L. Prescott",
          "J. Urbig",
          "L. Goretzka",
          "R. Guerreiro",
          "A. Davies",
          "N. Jackson",
          "T. Bischof",
          "L. Karl",
          "Kim Min-Jae",
          "H. Ito",
          "J. Musiala"
        ]
      }
    },
    "total_chat": 20
  }
  ```

- **Response Body** (`ChatResponse`):
  Berisi `array of object` chat yang memuat `username`, teks `message`, dan `persona` penonton (e.g., *fanatik, haters, dll*).

  ```json
  {
    "chats": [
      {
        "username": "rizky",
        "message": "Ayo Madrid masih ada injury time!! Comeback pliss 😭🔥",
        "persona": "fanatik"
      },
      {
        "username": "budi",
        "message": "Pergantian Pavlovic ke Goretzka barusan telat banget sih, harusnya dari menit 80 buat tahan bola.",
        "persona": "analis_sok_tau"
      },
      {
        "username": "siti",
        "message": "Tadi Musiala dapet kartu kuning ganteng banget mukanya pas pasrah gitu 😍",
        "persona": "fans_cewek"
      }
    ]
  }
  ```

---

## ⚠️ Keamanan & Validasi (Anti-Abuse)
- Nilai `total_chat` akan divalidasi ke nilai default (atau tidak boleh sangat besar) berdasarkan schema.
- Data input divalidasi dengan `Pydantic` untuk mencegah celah *Prompt Injection* serta pengeluaran biaya API LLM yang tidak perlu.
