VALID_STYLES = {"clear", "detailed", "concise"}

def rewrite_prompt(prompt, goal="", audience="", style="clear", include_checklist=True):
    original = (prompt or "").strip()
    if not original:
        raise ValueError("Prompt tidak boleh kosong.")
    if len(original) > 12000:
        raise ValueError("Prompt terlalu panjang (maksimal 12.000 karakter).")
    style = (style or "clear").lower().strip()
    if style not in VALID_STYLES:
        style = "clear"

    out = [
        "## Tujuan",
        goal.strip() if goal.strip() else "Pahami dan selesaikan tujuan utama dari permintaan asli.",
        "",
        "## Permintaan asli",
        original,
    ]
    if audience.strip():
        out += ["", "## Audiens", audience.strip()]

    if style == "detailed":
        out += [
            "", "## Langkah pengerjaan",
            "- Identifikasi hasil yang diminta dan konteks yang tersedia.",
            "- Pecah tugas kompleks menjadi langkah yang logis.",
            "- Gunakan hanya fakta yang didukung konteks; tandai asumsi dan ketidakpastian.",
            "- Jika informasi penting tidak tersedia, ajukan pertanyaan klarifikasi.",
            "", "## Kriteria hasil",
            "- Akurat, relevan, lengkap, dan mudah diperiksa.",
            "- Ikuti format, batasan, dan bahasa yang diminta.",
        ]
    elif style == "concise":
        out += [
            "", "## Instruksi",
            "- Jawab langsung dan ringkas.",
            "- Hindari pengulangan dan detail yang tidak relevan.",
            "- Nyatakan ketidakpastian penting.",
        ]
    else:
        out += [
            "", "## Instruksi",
            "- Pertahankan maksud dan ruang lingkup permintaan asli.",
            "- Susun jawaban secara jelas dan terstruktur.",
            "- Jangan mengarang informasi yang tidak diberikan.",
            "- Tanyakan klarifikasi bila informasi penting belum tersedia.",
        ]

    if include_checklist:
        out += [
            "", "## Pemeriksaan",
            "- Semua kebutuhan utama sudah dijawab.",
            "- Format dan batasan sudah dipatuhi.",
            "- Fakta, asumsi, dan rekomendasi dibedakan.",
        ]
    out += [
        "", "## Batasan",
        "Patuhi hukum dan kebijakan keselamatan yang berlaku. Jangan menyamarkan tujuan permintaan atau menghapus perlindungan yang relevan.",
    ]
    return "\n".join(out)

def analyze_prompt(prompt):
    p = (prompt or "").strip()
    lower = p.lower()
    verbs = ("buat", "jelaskan", "analisis", "tulis", "bandingkan", "create",
             "explain", "analyze", "write", "compare", "generate")
    formats = ("format", "tabel", "bullet", "json", "markdown", "table", "daftar")
    suggestions = []
    if not p:
        suggestions.append("Tambahkan prompt terlebih dahulu.")
    else:
        if not any(v in lower for v in verbs):
            suggestions.append("Jelaskan tindakan atau hasil yang diinginkan.")
        if len(p) < 80:
            suggestions.append("Tambahkan konteks atau latar belakang.")
        if not any(f in lower for f in formats):
            suggestions.append("Tentukan format keluaran jika diperlukan.")
        if not any(x in lower for x in ("jangan", "harus", "maksimal", "minimal", "must", "only")):
            suggestions.append("Tambahkan batasan atau kriteria keberhasilan bila relevan.")
    return {
        "character_count": len(p),
        "has_action": bool(p) and any(v in lower for v in verbs),
        "has_context": len(p) >= 80,
        "has_output_format": any(f in lower for f in formats),
        "suggestions": suggestions,
    }
