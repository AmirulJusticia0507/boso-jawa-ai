import { useEffect, useState } from "react";
import {
  CopyButton,
  PageHeader,
  buttonCls,
  cardCls,
  errorCls,
  inputCls,
} from "../components/ui";
import BookmarkButton from "../components/BookmarkButton";
import {
  ApiError,
  getSanskertaCategories,
  searchSanskerta,
} from "../services/api";
import type { SanskritCategoryItem, SanskritItem } from "../types/basa";

const IAST_CHARS = ["ā", "ī", "ū", "ṛ", "ś", "ṣ", "ñ", "ṭ", "ḍ", "ṇ", "ṃ", "ḥ"];

const SANGKALA_NUMBERS = [
  { angka: "1", devanagari: "एक", iast: "eka", jawa: "siji / sawiji" },
  { angka: "2", devanagari: "द्वि", iast: "dvi", jawa: "loro / kalih" },
  { angka: "3", devanagari: "त्रि", iast: "tri", jawa: "telu / tiga" },
  { angka: "4", devanagari: "चतुर्", iast: "catur", jawa: "papat / sekawan" },
  { angka: "5", devanagari: "पञ्च", iast: "pañca", jawa: "lima / gangsal" },
  { angka: "6", devanagari: "षष्", iast: "ṣaṣ", jawa: "enem / sad" },
  { angka: "7", devanagari: "सप्त", iast: "sapta", jawa: "pitu" },
  { angka: "8", devanagari: "अष्ट", iast: "aṣṭa", jawa: "wolu" },
  { angka: "9", devanagari: "नव", iast: "nava", jawa: "sanga" },
  { angka: "10", devanagari: "दश", iast: "daśa", jawa: "sepuluh / dasa" },
];

export default function Sanskerta() {
  const [rows, setRows] = useState<SanskritItem[]>([]);
  const [categories, setCategories] = useState<SanskritCategoryItem[]>([]);
  const [wordClasses, setWordClasses] = useState<string[]>([]);
  const [totalEntries, setTotalEntries] = useState(0);

  const [q, setQ] = useState("");
  const [kategori, setKategori] = useState<string>("all");
  const [kelasKata, setKelasKata] = useState<string>("all");
  const [page, setPage] = useState(1);
  const [requestedPage, setRequestedPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [hasNext, setHasNext] = useState(false);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [showGuide, setShowGuide] = useState(false);

  useEffect(() => {
    let cancelled = false;
    getSanskertaCategories()
      .then((res) => {
        if (cancelled) return;
        setCategories(res.categories);
        setWordClasses(res.word_classes);
        setTotalEntries(res.total_entries);
      })
      .catch(() => {
        /* Tetap lanjut meski metadata kategori gagal dimuat */
      });
    return () => {
      cancelled = true;
    };
  }, []);

  useEffect(() => {
    let cancelled = false;

    async function load() {
      setLoading(true);
      setError("");
      try {
        const res = await searchSanskerta({
          q: q.trim() === "" ? undefined : q.trim(),
          kategori: kategori === "all" ? undefined : kategori,
          kelas_kata: kelasKata === "all" ? undefined : kelasKata,
          limit: 12,
          page: requestedPage,
        });
        if (cancelled) return;
        setRows(res.data);
        setTotal(res.total);
        setPage(res.page);
        setHasNext(res.has_next);
      } catch (err) {
        if (cancelled) return;
        setRows([]);
        setError(err instanceof ApiError ? err.message : "Terjadi kesalahan.");
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    const timer = setTimeout(load, 200);
    return () => {
      cancelled = true;
      clearTimeout(timer);
    };
  }, [q, kategori, kelasKata, requestedPage]);

  function insertIast(char: string) {
    setQ((prev) => `${prev}${char}`);
    setRequestedPage(1);
  }

  return (
    <section className="space-y-5">
      <PageHeader
        aksara="संस्कृतम् • ꦱꦤ꧀ꦱ꧀ꦏꦼꦂꦠ"
        title="Kamus Bahasa Sanskerta"
        desc="Goleki kosakata Sanskerta lengkap: aksara Devanagari, transliterasi IAST, akar kata (dhātu), arti Indonesia, lan serapan ing Basa Jawa / Kawi."
      />

      <div className={cardCls}>
        <div className="flex flex-wrap items-center justify-between gap-2">
          <p className="text-sm text-ink-900/80 dark:text-cream-200/80">
            Total korpus:{" "}
            <strong className="text-sogan-900 dark:text-prada-300">
              {totalEntries || total}
            </strong>{" "}
            entri kurasi. Pencarian ndhukung Devanagari, IAST (tanpa/karo diakritik),
            Latin, arti Indonesia, lan serapan Jawa.
          </p>
          <button
            type="button"
            onClick={() => setShowGuide((v) => !v)}
            className="rounded-full border border-cream-200 bg-cream-50 px-3.5 py-1 text-xs font-semibold text-sogan-800 transition hover:bg-cream-100 dark:border-sogan-700 dark:bg-sogan-800 dark:text-cream-200 dark:hover:bg-sogan-700"
          >
            {showGuide
              ? "Tutup Panduan IAST & Sengkala"
              : "Panduan IAST & Angka Sengkala"}
          </button>
        </div>

        {showGuide && (
          <div className="mt-4 space-y-4 rounded-xl border border-cream-200 bg-cream-50/70 p-4 text-sm dark:border-sogan-700 dark:bg-sogan-800/60">
            <div>
              <h3 className="font-display text-base font-bold text-sogan-900 dark:text-cream-50">
                Panduan Diakritik IAST (International Alphabet of Sanskrit Transliteration)
              </h3>
              <p className="mt-1 text-xs text-ink-900/75 dark:text-cream-200/75">
                Sampeyan bisa ngetik tanpa diakritik (contone <code>santi</code> kanggo{" "}
                <code>śānti</code> utawa <code>jnana</code> kanggo <code>jñāna</code>).
                Garis dhuwur (<code>ā, ī, ū</code>) nandhani vokal dawa;{" "}
                <code>ś / ṣ</code> diwaca kaya <em>sy/sh</em>;{" "}
                <code>ṛ</code> diwaca <em>ri/re</em>.
              </p>
            </div>
            <div>
              <h4 className="font-display text-sm font-bold text-sogan-900 dark:text-cream-50">
                Angka Sanskerta ing Candrasengkala Jawa
              </h4>
              <div className="mt-2 grid grid-cols-2 gap-2 sm:grid-cols-5">
                {SANGKALA_NUMBERS.map((item) => (
                  <div
                    key={item.angka}
                    className="rounded-lg border border-cream-200 bg-white px-2.5 py-2 text-center dark:border-sogan-700 dark:bg-sogan-900"
                  >
                    <span className="text-xs font-bold text-prada-600 dark:text-prada-400">
                      {item.angka}
                    </span>
                    <p className="text-base font-semibold text-sogan-900 dark:text-cream-50">
                      {item.devanagari}
                    </p>
                    <p className="text-xs font-medium text-sogan-700 dark:text-prada-300">
                      {item.iast}
                    </p>
                    <p className="text-[11px] text-ink-900/65 dark:text-cream-200/65">
                      {item.jawa}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="space-y-3">
        <div className="flex flex-wrap gap-2">
          <div className="relative min-w-[240px] flex-1">
            <input
              value={q}
              onChange={(e) => {
                setQ(e.target.value);
                setRequestedPage(1);
              }}
              placeholder="Goleki tembung Sanskerta, Devanagari, arti, utawa serapan Jawa…"
              aria-label="Kata kunci kamus Sanskerta"
              className={inputCls}
            />
          </div>
          {wordClasses.length > 0 && (
            <select
              aria-label="Filter kelas kata"
              value={kelasKata}
              onChange={(e) => {
                setKelasKata(e.target.value);
                setRequestedPage(1);
              }}
              className={`${inputCls} max-w-xs`}
            >
              <option value="all">Kabeh Kelas Kata</option>
              {wordClasses.map((wc) => (
                <option key={wc} value={wc}>
                  {wc}
                </option>
              ))}
            </select>
          )}
          {(q !== "" || kategori !== "all" || kelasKata !== "all") && (
            <button
              type="button"
              onClick={() => {
                setQ("");
                setKategori("all");
                setKelasKata("all");
                setRequestedPage(1);
              }}
              className="rounded-xl border border-cream-200 bg-white px-4 py-2 text-sm font-semibold text-sogan-800 hover:bg-cream-100 dark:border-sogan-700 dark:bg-sogan-800 dark:text-cream-200 dark:hover:bg-sogan-700"
            >
              Reset
            </button>
          )}
        </div>

        <div className="flex flex-wrap items-center gap-1.5">
          <span className="mr-1 text-xs font-medium text-ink-900/60 dark:text-cream-200/60">
            Sisipake IAST:
          </span>
          {IAST_CHARS.map((ch) => (
            <button
              key={ch}
              type="button"
              onClick={() => insertIast(ch)}
              className="rounded-md border border-cream-200 bg-white px-2 py-0.5 text-xs font-semibold text-sogan-800 hover:bg-cream-100 dark:border-sogan-700 dark:bg-sogan-800 dark:text-cream-200 dark:hover:bg-sogan-700"
            >
              {ch}
            </button>
          ))}
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => {
              setKategori("all");
              setRequestedPage(1);
            }}
            className={`rounded-full px-3.5 py-1 text-xs font-semibold transition ${
              kategori === "all"
                ? "bg-sogan-800 text-cream-50 dark:bg-prada-500 dark:text-sogan-950"
                : "border border-cream-200 bg-white text-sogan-800 hover:bg-cream-100 dark:border-sogan-700 dark:bg-sogan-800 dark:text-cream-200 dark:hover:bg-sogan-700"
            }`}
          >
            Kabeh ({totalEntries || total})
          </button>
          {categories.map((cat) => (
            <button
              key={cat.name}
              type="button"
              onClick={() => {
                setKategori(cat.name);
                setRequestedPage(1);
              }}
              className={`rounded-full px-3.5 py-1 text-xs font-semibold transition ${
                kategori === cat.name
                  ? "bg-sogan-800 text-cream-50 dark:bg-prada-500 dark:text-sogan-950"
                  : "border border-cream-200 bg-white text-sogan-800 hover:bg-cream-100 dark:border-sogan-700 dark:bg-sogan-800 dark:text-cream-200 dark:hover:bg-sogan-700"
              }`}
            >
              {cat.name} ({cat.count})
            </button>
          ))}
        </div>
      </div>

      {error !== "" && <p className={errorCls}>{error}</p>}

      {loading && (
        <p className="text-sm text-ink-900/60 dark:text-cream-200/60">
          Ngoleki kosakata Sanskerta…
        </p>
      )}

      {!loading && rows.length === 0 && error === "" && (
        <p className="text-sm text-ink-900/60 dark:text-cream-200/60">
          Tembung ora ketemu. Coba tembung kunci liyane utawa reset filter.
        </p>
      )}

      {!loading && total > 0 && (
        <p className="text-sm text-ink-900/70 dark:text-cream-200/70">
          Ketemu <strong className="text-sogan-900 dark:text-cream-50">{total}</strong>{" "}
          entri Sanskerta (kaca {page}).
        </p>
      )}

      <div className="grid gap-4 md:grid-cols-2">
        {rows.map((entry) => (
          <article key={entry.id} className={`${cardCls} mt-0 flex flex-col justify-between`}>
            <div>
              <div className="flex items-start justify-between gap-3">
                <div>
                  <p className="text-3xl font-bold tracking-wide text-sogan-900 dark:text-prada-300">
                    {entry.devanagari}
                  </p>
                  <div className="mt-1 flex flex-wrap items-baseline gap-2">
                    <h3 className="font-display text-xl font-bold text-sogan-900 dark:text-cream-50">
                      {entry.iast}
                    </h3>
                    {entry.latin !== entry.iast && (
                      <span className="text-xs text-ink-900/60 dark:text-cream-200/60">
                        ({entry.latin})
                      </span>
                    )}
                  </div>
                </div>
                <div className="flex shrink-0 items-center gap-2">
                  <CopyButton text={`${entry.devanagari} (${entry.iast})`} />
                  <BookmarkButton
                    resourceType="sanskerta"
                    resourceId={entry.id}
                    title={`${entry.iast} — ${entry.devanagari}`}
                  />
                </div>
              </div>

              <div className="mt-2 flex flex-wrap gap-1.5">
                <span className="rounded-full bg-cream-100 px-2.5 py-0.5 text-xs font-medium text-sogan-800 dark:bg-sogan-800 dark:text-prada-300">
                  {entry.kategori}
                </span>
                <span className="rounded-full border border-cream-200 px-2.5 py-0.5 text-xs font-medium text-ink-900/70 dark:border-sogan-700 dark:text-cream-200/70">
                  {entry.kelas_kata}
                </span>
              </div>

              <dl className="mt-3 space-y-1.5 text-sm">
                <div>
                  <dt className="inline font-semibold text-sogan-700 dark:text-prada-300">
                    Arti Indonesia:{" "}
                  </dt>
                  <dd className="inline text-ink-900 dark:text-cream-100">
                    {entry.arti_indonesia}
                  </dd>
                </div>
                <div>
                  <dt className="inline font-semibold text-sogan-700 dark:text-prada-300">
                    Serapan Jawa / Kawi:{" "}
                  </dt>
                  <dd className="inline text-ink-900/85 dark:text-cream-200/85">
                    {entry.serapan_jawa}
                  </dd>
                </div>
                <div>
                  <dt className="inline font-semibold text-sogan-700 dark:text-prada-300">
                    Akar Kata (Dhātu):{" "}
                  </dt>
                  <dd className="inline text-ink-900/75 dark:text-cream-200/75">
                    {entry.akar_kata}
                  </dd>
                </div>
              </dl>
            </div>

            <p className="mt-3 border-l-2 border-prada-500 pl-3 text-xs italic leading-relaxed text-ink-900/75 dark:text-cream-200/75">
              {entry.contoh_kalimat}
            </p>
          </article>
        ))}
      </div>

      {total > 0 && (page > 1 || hasNext) && (
        <div className="flex items-center justify-between pt-2">
          <button
            type="button"
            disabled={page <= 1 || loading}
            onClick={() => setRequestedPage((p) => Math.max(1, p - 1))}
            className={buttonCls}
          >
            ← Sadurunge
          </button>
          <span className="text-sm text-ink-900/70 dark:text-cream-200/70">
            Kaca {page}
          </span>
          <button
            type="button"
            disabled={!hasNext || loading}
            onClick={() => setRequestedPage((p) => p + 1)}
            className={buttonCls}
          >
            Sabanjure →
          </button>
        </div>
      )}
    </section>
  );
}
