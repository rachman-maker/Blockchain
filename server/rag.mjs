import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DATA_PATH = path.join(__dirname, "data", "pengetahuan-lokal.json");

const KATA_UMUM = new Set([
  "yang",
  "dan",
  "dari",
  "ini",
  "itu",
  "apa",
  "apakah",
  "gimana",
  "bagaimana",
  "dengan",
  "untuk",
  "atau",
  "nggak",
  "tidak",
  "kalau",
  "ada",
  "adalah",
  "saya",
  "aku",
  "kamu",
  "bisa",
  "masih",
  "produk",
  "beasiswa",
  "granttrace",
  "kampus",
  "tentang",
  "jelaskan",
  "tolong",
  "mohon",
  "sudah",
  "belum",
  "siapa",
  "kapan",
  "dimana",
  "kenapa",
  "mengapa",
  "berapa",
  "pertama",
  "kedua",
  "indonesia",
]);

function tokenisasi(teks) {
  return String(teks || "")
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\s-]/gu, " ")
    .split(/\s+/)
    .map((k) => k.trim())
    .filter((k) => k.length >= 3 && !KATA_UMUM.has(k));
}

function bacaCatatan() {
  const raw = fs.readFileSync(DATA_PATH, "utf-8");
  return JSON.parse(raw);
}

function cocokKata(kataTanya, kataCatatan) {
  if (kataTanya === kataCatatan) return true;
  if (kataTanya.length >= 4 && kataCatatan.startsWith(kataTanya)) return true;
  if (kataCatatan.length >= 4 && kataTanya.startsWith(kataCatatan)) return true;
  return false;
}

export function cariCatatan(pertanyaan, maks = 3) {
  const kataTanya = [...new Set(tokenisasi(pertanyaan))];
  if (kataTanya.length === 0) return [];

  const daftar = bacaCatatan();
  const hasil = [];

  for (const item of daftar) {
    const teksGabungan = [
      item.judul || "",
      ...(Array.isArray(item.kata_kunci) ? item.kata_kunci : []),
      item.isi || "",
    ].join(" ");

    const kataCatatan = [
      ...new Set(
        teksGabungan
          .toLowerCase()
          .replace(/[^\p{L}\p{N}\s-]/gu, " ")
          .split(/\s+/)
          .filter((k) => k.length >= 3)
      ),
    ];

    let skor = 0;
    for (const kt of kataTanya) {
      if (kataCatatan.some((kc) => cocokKata(kt, kc))) {
        skor += 1;
      }
    }

    if (skor > 0) {
      hasil.push({ item, skor });
    }
  }

  hasil.sort((a, b) => b.skor - a.skor);
  return hasil.slice(0, maks).map((x) => x.item);
}

export function susunKonteks(daftar) {
  if (!Array.isArray(daftar) || daftar.length === 0) return "";
  return daftar
    .map(
      (c) =>
        `[${c.id}] ${c.judul} (${c.jenis}; sumber: ${c.sumber})\n${c.isi}`
    )
    .join("\n\n");
}
