#!/usr/bin/env python3
"""
Agent 12: Executive Policy Brief Writer (PB-HPI-2026-001)
Generates a formal PDF Policy Brief for Mahkamah Agung RI leadership using ReportLab.
"""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

OUT_PDF = Path(__file__).resolve().parents[1] / "policy_brief" / "Policy_Brief_RUU_HPI_MA_RI_2026.pdf"
REPO_PDF = OUT_PDF

RESEARCH_STATEMENT_ID = (
    "RUU HPI saat ini belum memuat data kuantitatif perkara maupun statistik lintas negara "
    "secara terperinci. Tidak terdapat angka perkara atau pola sengketa HPI nasional yang dapat "
    "dipastikan dari bahan yang tersedia. Statistik dan tren empiris memerlukan penelitian tersendiri."
)


def build_pdf():
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    REPO_PDF.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=2.0 * cm,
        rightMargin=2.0 * cm,
        topMargin=2.0 * cm,
        bottomMargin=2.0 * cm,
        title="Policy Brief PB-HPI-2026-001: RUU HPI & Kesiapan Peradilan Indonesia",
        author="Indonesian Judicial College (JPAIS-IJC)",
    )

    styles = getSampleStyleSheet()
    navy = colors.HexColor("#0F172A")
    slate = colors.HexColor("#334155")
    accent = colors.HexColor("#1E3A8A")
    warn_bg = colors.HexColor("#FEF3C7")

    s_kicker = ParagraphStyle("Kicker", parent=styles["Normal"], fontSize=8.5, textColor=accent, fontName="Helvetica-Bold", spaceAfter=4)
    s_title = ParagraphStyle("Title", parent=styles["Heading1"], fontSize=16, leading=20, textColor=navy, fontName="Helvetica-Bold", spaceAfter=6)
    s_meta = ParagraphStyle("Meta", parent=styles["Normal"], fontSize=9, textColor=slate, spaceAfter=10)
    s_h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=11.5, leading=15, textColor=navy, fontName="Helvetica-Bold", spaceBefore=10, spaceAfter=4)
    s_body = ParagraphStyle("Body", parent=styles["Normal"], fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1E293B"), spaceAfter=6)
    s_bullet = ParagraphStyle("Bullet", parent=s_body, leftIndent=14, firstLineIndent=-8, spaceAfter=4)
    s_box = ParagraphStyle("Box", parent=styles["Normal"], fontSize=8.8, leading=12.5, textColor=colors.HexColor("#78350F"))

    story = []
    story.append(Paragraph("POLICY BRIEF PB-HPI-2026-001 | RESEARCH ANALYSIS (NOT OFFICIAL MA RI POSITION)", s_kicker))
    story.append(Paragraph("Kesiapan Peradilan Indonesia Menghadapi Pembahasan 387 DIM RUU Hukum Perdata Internasional (2027)", s_title))
    story.append(Paragraph("Disusun oleh: Indonesian Judicial College (JPAIS-IJC) &bull; Tanggal: 8 Desember 2026 &bull; Versi: 1.1.0", s_meta))

    # Mandatory Empirical Limitation Box
    box_tbl = Table([[Paragraph(f"<b>Pernyataan Batasan Empiris:</b> {RESEARCH_STATEMENT_ID}", s_box)]], colWidths=[17.0 * cm])
    box_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), warn_bg),
        ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#D97706")),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(box_tbl)
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. Ringkasan Eksekutif & Konteks Legislatif Terkini", s_h2))
    story.append(Paragraph(
        "Pada <b>7 Desember 2026</b>, Panitia Khusus (Pansus) DPR RI menyerahkan <b>387 Daftar Inventarisasi Masalah (DIM)</b> "
        "RUU Hukum Perdata Internasional (RUU HPI)—terdiri atas 262 DIM batang tubuh dan 125 DIM penjelasan (dengan 40 DIM tetap disepakati)—"
        "kepada Pemerintah (Kementerian Hukum) untuk mulai dibahas pada masa sidang <b>Januari 2027</b>. Momentum ini beriringan dengan "
        "bergabungnya Indonesia sebagai <b>Anggota ke-94 Hague Conference on Private International Law (HCCH)</b> pada 11 Agustus 2026 "
        "(berdasarkan Perpres No. 98 Tahun 2025) serta implementasi Layanan Apostille (Perpres No. 2 Tahun 2021 dan Permenkum No. 50 Tahun 2025).",
        s_body
    ))
    story.append(Paragraph(
        "RUU HPI (11 Bab, 69 Pasal dalam rancangan yang dianalisis) menggantikan kerangka kolonial yang terfragmentasi (Pasal 16–18 AB 1847 "
        "dan Pasal 436 Rv) dengan kodifikasi modern atas tiga pilar utama: (i) yurisdiksi internasional pengadilan Indonesia, "
        "(ii) penunjukan hukum yang berlaku (<i>choice of law</i> &amp; <i>connecting factors</i>), dan (iii) pengakuan serta pelaksanaan putusan pengadilan asing.",
        s_body
    ))

    story.append(Paragraph("2. Basis Bukti Terbatas & Temuan Proksi Institusional", s_h2))
    story.append(Paragraph(
        "Meskipun statistik nasional perkara HPI belum tersedia, dua sumber data administratif terverifikasi memberikan gambaran awal beban kerja lintas batas:",
        s_body
    ))
    data_tbl = Table([
        ["Sumber Data Terverifikasi", "Cakupan & Sifat Data", "Temuan Kuantitatif Utama (Non-Ekstrapolatif)"],
        ["Data Rogatori MA RI (2025)", "61 Negara; permintaan bantuan teknis penyampaian panggilan & pemberitahuan", "Total 883 permohonan: 188 Peradilan Agama (119 panggilan, 69 pemberitahuan) & 695 Peradilan Umum (409 panggilan, 286 pemberitahuan). Top 5: Singapura (173), AS (102), Malaysia (79), Australia (54), Jepang (49)."],
        ["Kompilasi 6 PTA Peradilan Agama (2020–2025; data terbit v1.1.0: 20.565 rekaman, k>=5 termasuk kewarganegaraan)", "20.684 perkara mentah berunsur asing di 6 wilayah PTA (Surabaya, Bandung, Bali, Mataram, Makassar, Kepri)", "98,3% (20.328) melibatkan WNI-WNI dengan domisili/unsur luar negeri (pekerja migran/diaspora); 1,7% (353) campuran WNI-WNA; 3 perkara WNA-WNA. Bukan sensus nasional."],
        ["Bank Isu Mikro DIM RUU HPI (DIM 215–290)", "76 isu mikro terstruktur pada Penjelasan Umum & Pasal 1–68", "Konsentrasi tertinggi pada Pengakuan & Eksekusi Putusan Asing (17 isu), Asas Umum HPI (13), Hukum Keluarga Internasional (8), dan Yurisdiksi (7)."],
    ], colWidths=[4.2 * cm, 4.8 * cm, 8.0 * cm])
    data_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), navy),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.2),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(data_tbl)
    story.append(Spacer(1, 6))

    story.append(Paragraph("3. Risiko Praktik Peradilan & Implikasi bagi Mahkamah Agung RI", s_h2))
    for b in [
        "<b>Risiko Jalur Ganda Arbitrase vs. Putusan Asing:</b> Tanpa pagar <i>lex specialis</i> yang eksplisit, rezim eksekuatur putusan pengadilan asing dalam RUU HPI berisiko tumpang tindih dengan UU No. 30 Tahun 1999, PERMA No. 1 Tahun 1990, dan PERMA No. 3 Tahun 2023 (arbitrase internasional) serta UU Kepailitan dan UU PFII.",
        "<b>Inkonsistensi Standar <i>Habitual Residence</i> &amp; <i>Most Real and Substantial Connection</i>:</b> Konsep baru ini menuntut pedoman operasional agar tidak terjadi disparitas penentuan yurisdiksi antar Pengadilan Negeri dan Pengadilan Agama.",
        "<b>Pengujian Hukum Asing &amp; Ketertiban Umum (<i>Ordre Public</i>):</b> Tanpa protokol pembuktian hukum asing (<i>foreign law ascertainment</i>) dan batasan ketat <i>ordre public</i>, hakim berisiko kembali pada bias <i>lex fori</i>.",
        "<b>Transisi Perkara Berjalan &amp; <i>Treaty Inventory</i>:</b> Diperlukan ketentuan peralihan yang jelas bagi <i>pending cases</i> dan mekanisme inventarisasi perjanjian timbal balik (termasuk kesiapan pasca-keanggotaan HCCH 2026).",
    ]:
        story.append(Paragraph(f"&bull; {b}", s_bullet))

    story.append(Paragraph("4. Rekomendasi Posisi & Langkah Implementasi MA RI (2027)", s_h2))
    for r in [
        "<b>1. Penegasan Klausula <i>Lex Specialis</i> dalam Pembahasan DIM Januari 2027:</b> Mengusulkan rumusan tegas bahwa RUU HPI bersifat <i>lex generalis</i> dan tidak mengubah rezim eksekusi arbitrase internasional (UU 30/1999 &amp; PERMA 3/2023) maupun peradilan khusus.",
        "<b>2. Pemisahan Tegas Pengakuan (<i>Recognition</i>) vs. Eksekusi (<i>Enforcement</i>):</b> Memastikan putusan status personal asing (perceraian/adopsi) dibedakan dari putusan kondemnator yang mensyaratkan eksekuatur tanpa <i>merits review</i>.",
        "<b>3. Persiapan PERMA/SEMA Pedoman Teknis HPI:</b> Menyusun pedoman uji titik taut digital (kontrak elektronik &amp; PMH lintas batas), pembuktian hukum asing, dan sinkronisasi layanan Apostille (Permenkum 50/2025).",
        "<b>4. Penandaan Perkara HPI pada SIPP &amp; Direktori Putusan:</b> Menambahkan tag metadata terstruktur unsur asing di PN dan PA guna menutup kesenjangan data empiris nasional.",
    ]:
        story.append(Paragraph(r, s_bullet))

    doc.build(story)
    import shutil
    print(f"PDF Policy Brief created: {OUT_PDF}")


if __name__ == "__main__":
    build_pdf()
