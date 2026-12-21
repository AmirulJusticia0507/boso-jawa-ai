"""Kamus Bahasa Sanskerta (Devanagari, IAST, Serapan Jawa/Kawi, & Arti Indonesia)."""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass

SANSKRIT_CATEGORIES: tuple[str, ...] = (
    "Filsafat & Etika",
    "Alam & Kosmos",
    "Manusia & Jiwa",
    "Ilmu & Bahasa",
    "Kepemimpinan & Sosial",
    "Sifat & Keadaan",
    "Angka & Waktu",
    "Seni & Budaya",
)

SANSKRIT_WORD_CLASSES: tuple[str, ...] = (
    "Nomina (Nāma)",
    "Adjektiva (Viśeṣaṇa)",
    "Verba / Akar (Dhātu)",
    "Numeralia (Saṃkhyā)",
    "Partikel / Prefiks",
)

_DIACRITIC_MAP = str.maketrans(
    {
        "ā": "a",
        "ī": "i",
        "ū": "u",
        "ṛ": "r",
        "ṝ": "r",
        "ḷ": "l",
        "ḹ": "l",
        "ē": "e",
        "ō": "o",
        "ṃ": "m",
        "ṁ": "m",
        "ḥ": "h",
        "ṅ": "n",
        "ñ": "n",
        "ṭ": "t",
        "ḍ": "d",
        "ṇ": "n",
        "ś": "s",
        "ṣ": "s",
        "ç": "c",
    }
)


@dataclass(frozen=True)
class SanskritEntry:
    id: int
    devanagari: str
    iast: str
    latin: str
    arti_indonesia: str
    serapan_jawa: str
    kategori: str
    kelas_kata: str
    akar_kata: str
    contoh_kalimat: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "devanagari": self.devanagari,
            "iast": self.iast,
            "latin": self.latin,
            "arti_indonesia": self.arti_indonesia,
            "serapan_jawa": self.serapan_jawa,
            "kategori": self.kategori,
            "kelas_kata": self.kelas_kata,
            "akar_kata": self.akar_kata,
            "contoh_kalimat": self.contoh_kalimat,
        }


def normalize_sanskrit_text(text: str) -> str:
    """Normalize IAST diacritics and case for forgiving Sanskrit search."""
    lowered = unicodedata.normalize("NFC", text.strip().lower())
    mapped = lowered.translate(_DIACRITIC_MAP)
    decomposed = unicodedata.normalize("NFD", mapped)
    return "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")


def _build_corpus() -> tuple[SanskritEntry, ...]:
    raw_entries = [
        # === 1. Filsafat & Etika ===
        ("धर्म", "dharma", "dharma", "kebenaran, kewajiban moral, hukum alam, kebajikan", "darma (budi pekerti, kewajiban luhur, amal bakti)", "Filsafat & Etika", "Nomina (Nāma)", "√dhṛ (menopang, memelihara)", "Dharmo rakṣati rakṣitaḥ — Dharma melindungi orang yang menjaganya."),
        ("सत्य", "satya", "satya", "kebenaran sejati, kejujuran, kesetiaan", "satya / setya (setia, jujur, tulus)", "Filsafat & Etika", "Nomina (Nāma)", "√as (ada, nyata)", "Satyameva jayate — Kebenaran sajati sing bakal menang."),
        ("कर्म", "karma", "karma", "perbuatan, tindakan, hukum sebab akibat", "karma (lelakon, wohing pakarti)", "Filsafat & Etika", "Nomina (Nāma)", "√kṛ (melakukan, membuat)", "Karmanye vādhikāraste — Kewajibanmu mung tumindak kanthi becik."),
        ("मोक्ष", "mokṣa", "moksa", "pembebasan rohani, kelepasan sempurna", "moksa (sampurnaning urip, kamardikan batin)", "Filsafat & Etika", "Nomina (Nāma)", "√muc (membebaskan)", "Mokṣa mūlaṃ guru kṛpā — Pembebasan berakar pada kasih guru."),
        ("शान्ति", "śānti", "santi", "kedamaian, ketenangan batin, ketenteraman", "santi (tentrem, ayem, katentreman)", "Filsafat & Etika", "Nomina (Nāma)", "√śam (tenang, reda)", "Oṃ śāntiḥ śāntiḥ śāntiḥ — Muga tentrem ing jiwa, raga, lan jagad."),
        ("अहिंसा", "ahiṃsā", "ahimsa", "tanpa kekerasan, kasih sayang terhadap semua makhluk", "ahimsa (ora gawe lara, welas asih)", "Filsafat & Etika", "Nomina (Nāma)", "a- + √hiṃs (tidak menyakiti)", "Ahiṃsā paramo dharmaḥ — Tanpa kekerasan iku darma paling luhur."),
        ("करुणा", "karuṇā", "karuna", "belas kasih, welas asih yang mendalam", "karuna (welas asih, rasa tresna marang sasama)", "Filsafat & Etika", "Nomina (Nāma)", "√kṛ (bertindak penuh kasih)", "Karuṇā hṛdaye vasati — Welas asih manggon ing jero ati."),
        ("प्रेम", "prema", "prema", "cinta kasih suci, kasih sayang tulus", "prema (katresnan suci, asih)", "Filsafat & Etika", "Nomina (Nāma)", "√prī (mencintai, menggembirakan)", "Prema sarva-bhūteṣu — Cinta kasih kanggo kabeh titah."),
        ("भक्ति", "bhakti", "bhakti", "pengabdian, kesetiaan, bakti yang tulus", "bakti / bekti (pangabekti, setya tuhu)", "Filsafat & Etika", "Nomina (Nāma)", "√bhaj (mengabdi, memuja)", "Mātṛ-pitṛ bhaktiḥ — Bakti marang ibu lan bapak."),
        ("त्याग", "tyāga", "tyaga", "pengorbanan, keikhlasan melepaskan keterikatan", "tyaga / rila (lila legawa, ikhlas)", "Filsafat & Etika", "Nomina (Nāma)", "√tyaj (melepaskan)", "Tyāgaḥ śāntiṃ dadāti — Keikhlasan nggawa katentreman."),
        ("पुण्य", "puṇya", "punya", "pahala kebajikan, amal baik, suci", "punya (kabecikan, ganjaran luhur)", "Filsafat & Etika", "Nomina (Nāma)", "√puṇ (berbuat suci/baik)", "Puṇya-karma sukha-pradam — Tumindak becik ngasilake kabagyan."),
        ("पाप", "pāpa", "papa", "dosa, perbuatan tercela, kemalangan", "papa (nistha, sangsara, dosa)", "Filsafat & Etika", "Nomina (Nāma)", "√pā (melanggar/celaka)", "Pāpaṃ na kartavyam — Ojo nindakake tumindak ala."),
        ("दान", "dāna", "dana", "pemberian, sedekah, kemurahan hati", "dana / dedana (paweweh, amal)", "Filsafat & Etika", "Nomina (Nāma)", "√dā (memberi)", "Dānaṃ bhūṣaṇam hastasya — Sedekah iku rerengganing tangan."),
        ("श्रद्धा", "śraddhā", "sraddha", "iman, keyakinan teguh, penghormatan", "sraddha / sadran (kapitayan, ngormati leluhur)", "Filsafat & Etika", "Nomina (Nāma)", "śrat + √dhā (menaruh hati)", "Śraddhāvān labhate jñānam — Wong kang mantep imane oleh kawruh."),
        ("विनय", "vinaya", "winaya", "kerendahan hati, tata krama, disiplin", "winaya (andhap asor, tata krama)", "Filsafat & Etika", "Nomina (Nāma)", "vi + √nī (membimbing dengan tertib)", "Vidyā dadāti vinayam — Ilmu kawruh nglairake andhap asor."),
        ("धैर्य", "dhairya", "dhairya", "kesabaran, keteguhan hati, keberanian tenang", "dira / sabar (keteguhan ati, tatag)", "Filsafat & Etika", "Nomina (Nāma)", "dhīra (teguh, bijaksana)", "Dhairyaṃ sarvatra sādhanam — Keteguhan ati iku sarana ing saben kahanan."),
        ("मैत्री", "maitrī", "maitri", "persahabatan, cinta kasih universal, kerukunan", "maitri / mitra (paseduluran, kekancan)", "Filsafat & Etika", "Nomina (Nāma)", "mitra (sahabat)", "Maitrī karuṇā muditā — Paseduluran, welas asih, lan rasa bungah."),
        ("योग", "yoga", "yoga", "penyatuan jiwa, disiplin rohani, keseimbangan", "yoga (samadi, manunggaling rasa)", "Filsafat & Etika", "Nomina (Nāma)", "√yuj (menyatukan)", "Yogaḥ karmasu kauśalam — Yoga iku kaprigelan ing tumindak."),
        # === 2. Alam & Kosmos ===
        ("सूर्य", "sūrya", "surya", "matahari, dewa surya, sumber cahaya", "surya (srengéngé, bagaskara)", "Alam & Kosmos", "Nomina (Nāma)", "√sūr / √svar (bersinar)", "Sūryaḥ jagataḥ cakṣuḥ — Surya iku mripaté jagad."),
        ("चन्द्र", "candra", "candra", "bulan, rembulan, cahaya sejuk", "candra (rembulan, sasi, candrasengkala)", "Alam & Kosmos", "Nomina (Nāma)", "√cand (bersinar lembut)", "Candraḥ śītala-raśmiḥ — Rembulan sumorot kanthi adem."),
        ("भूमि", "bhūmi", "bhumi", "bumi, tanah, tempat berpijak", "bumi / pratiwi (lemah, jagad)", "Alam & Kosmos", "Nomina (Nāma)", "√bhū (ada, tumbuh)", "Bhūmiḥ mātā sarva-bhūtānām — Bumi iku ibu tumrap kabeh titah."),
        ("आकाश", "ākāśa", "akasa", "langit, angkasa, ruang eter", "akasa / ngakasa (langit, awang-awang)", "Alam & Kosmos", "Nomina (Nāma)", "ā + √kāś (tampak luas, bersinar)", "Ākāśaṃ anantam — Angkasa iku jembar tanpa wates."),
        ("वायु", "vāyu", "wayu", "angin, udara, nafas kehidupan", "bayu (angin, daya urip)", "Alam & Kosmos", "Nomina (Nāma)", "√vā (bertiup)", "Vāyuḥ prāṇa-svarūpaḥ — Bayu iku wujudé napas urip."),
        ("अग्नि", "agni", "agni", "api, nyala, energi transformasi", "agni / dahana (geni, latu)", "Alam & Kosmos", "Nomina (Nāma)", "√ag (bergerak cepat/menyala)", "Agniḥ tamasaḥ hanta — Geni iku pangilang peteng."),
        ("जल", "jala", "jala", "air, cairan suci, sumber kehidupan", "jala / tirta (banyu, toya)", "Alam & Kosmos", "Nomina (Nāma)", "√jal (mengalir, membeku)", "Jalaṃ jīvanaṃ sarveṣām — Banyu iku panguripan tumrap kabeh."),
        ("समुद्र", "samudra", "samudra", "samudra, lautan luas", "samodra / segara (lautan jembar)", "Alam & Kosmos", "Nomina (Nāma)", "sam + udra (kumpulan air)", "Samudraḥ ratnākaraḥ — Samodra iku papané mutiara."),
        ("पर्वत", "parvata", "parwata", "gunung, bukit batu yang kokoh", "parwata / arga (gunung, redi)", "Alam & Kosmos", "Nomina (Nāma)", "parvan (beruas-ruas)", "Parvataḥ sthiraḥ tiṣṭhati — Gunung ngadeg kanthi jejeg."),
        ("नदी", "nadī", "nadi", "sungai, aliran air", "nadi / bengawan (kali, ilining banyu)", "Alam & Kosmos", "Nomina (Nāma)", "√nad (menggemuruh, mengalir)", "Nadī samudraṃ gacchati — Kali mili tumuju samodra."),
        ("वन", "vana", "wana", "hutan, rimba belantara", "wana (alas, wana wasa)", "Alam & Kosmos", "Nomina (Nāma)", "√van (tumbuh, menaungi)", "Vanaṃ prakṛteḥ śobhā — Alas iku kaendahaning alam."),
        ("नक्षत्र", "nakṣatra", "naksatra", "bintang, rasi bintang, gugus langit", "naksatra / kartika (lintang)", "Alam & Kosmos", "Nomina (Nāma)", "nakṣ (mencapai langit)", "Nakṣatrāṇi rātrau bhānti — Lintang-lintang sumunar ing wengi."),
        ("मेघ", "megha", "megha", "awan, mendung pembawa hujan", "mega (mendhung, ima)", "Alam & Kosmos", "Nomina (Nāma)", "√mih (mencurahkan air)", "Meghaḥ vṛṣṭiṃ dadāti — Mega nurunake udan."),
        ("वृष्टि", "vṛṣṭi", "wrsti", "hujan, curahan air dari langit", "wresti / jawah (udan)", "Alam & Kosmos", "Nomina (Nāma)", "√vṛṣ (menghujani)", "Vṛṣṭiḥ kṛṣeḥ ādhāraḥ — Udan iku dhasaring tetanen."),
        ("पुष्प", "puṣpa", "puspa", "bunga, kembang", "puspa / kusuma (kembang, sekar)", "Alam & Kosmos", "Nomina (Nāma)", "√puṣ (mekar, berkembang)", "Puṣpaṃ gandhena śobhate — Kembang katon endah amarga gandane."),
        ("वृक्ष", "vṛkṣa", "wrksa", "pohon, tumbuhan besar", "wreksa (wit-witan, kayu)", "Alam & Kosmos", "Nomina (Nāma)", "√vṛh / √vraśc (tumbuh tinggi)", "Vṛkṣaḥ chāyāṃ prayacchati — Wit menehi ayom."),
        ("प्रकाश", "prakāśa", "prakasa", "cahaya, sinar terang, pencerahan", "prakasa (pepadhang, sorot)", "Alam & Kosmos", "Nomina (Nāma)", "pra + √kāś (bersinar terang)", "Prakāśaḥ tamaḥ nāśayati — Pepadhang ngilangake pepeteng."),
        ("तमस्", "tamas", "tamas", "kegelapan, ketidaktahuan, sifat lamban", "tamas (peteng, pepeteng)", "Alam & Kosmos", "Nomina (Nāma)", "√tam (gelap, redup)", "Tamaso mā jyotirgamaya — Saka pepeteng tuntunen menyang pepadhang."),
        # === 3. Manusia & Jiwa ===
        ("आत्मा", "ātmā", "atma", "jiwa, roh sejati, diri terdalam", "atma (nyawa, sukma, jiwa)", "Manusia & Jiwa", "Nomina (Nāma)", "√at (bergerak, bernapas)", "Ātmā nityaḥ śāśvataḥ — Sukma iku langgeng salawase."),
        ("मनस्", "manas", "manas", "pikiran, batin, akal budi", "manah (ati, pikiran, galih)", "Manusia & Jiwa", "Nomina (Nāma)", "√man (berpikir)", "Mana eva manuṣyāṇāṃ kāraṇam — Pikiran iku sumbering tumindak manungsa."),
        ("बुद्धि", "buddhi", "buddhi", "kecerdasan, kebijaksanaan, nalar jernih", "budi (budi pekerti, akal budi)", "Manusia & Jiwa", "Nomina (Nāma)", "√budh (sadar, memahami)", "Buddhiḥ yasya balaṃ tasya — Sapa duwe budi, iku duwe kekuwatan."),
        ("प्राण", "prāṇa", "prana", "nafas hidup, energi vital", "prana (napas, daya urip)", "Manusia & Jiwa", "Nomina (Nāma)", "pra + √an (bernapas)", "Prāṇaḥ śarīraṃ dhārayati — Prana nyangga uriping raga."),
        ("हृदय", "hṛdaya", "hrdaya", "hati, jantung, pusat perasaan", "hredaya / wardaya (ati, kalbu)", "Manusia & Jiwa", "Nomina (Nāma)", "hṛd (hati)", "Hṛdaye satyaṃ vasati — Kebenaran manggon ing jero ati."),
        ("शरीर", "śarīra", "sarira", "tubuh, raga, jasmani", "sarira / slira (awak, raga)", "Manusia & Jiwa", "Nomina (Nāma)", "√śṝ (yang dapat lapuk)", "Śarīramādyaṃ khalu dharma-sādhanam — Raga iku sarana utama nindakake darma."),
        ("मनुष्य", "manuṣya", "manusya", "manusia, insan berakal budi", "manungsa (tiyang, wong)", "Manusia & Jiwa", "Nomina (Nāma)", "manu (leluhur manusia)", "Manuṣyaḥ viveka-śīlaḥ — Manungsa iku titah kang duwe nalar."),
        ("जीव", "jīva", "jiwa", "makhluk hidup, nyawa, roh individu", "jiwa (nyawa, urip)", "Manusia & Jiwa", "Nomina (Nāma)", "√jīv (hidup)", "Jīvo jīvasya jīvanam — Urip iku dadi panguripan tumrap liyan."),
        ("माता", "mātā", "mata", "ibu, bunda, sumber kasih", "mata / ibu (biyang, ibu)", "Manusia & Jiwa", "Nomina (Nāma)", "√mā (membentuk, mengasuh)", "Mātā guruṇāṃ garīyasī — Ibu iku guru kang paling mulya."),
        ("पिता", "pitā", "pita", "ayah, bapak, pelindung keluarga", "pita / rama (bapak, sudarma)", "Manusia & Jiwa", "Nomina (Nāma)", "√pā (melindungi)", "Pitā rakṣati kaumāre — Bapak ngayomi ing mangsa enom."),
        ("पुत्र", "putra", "putra", "anak laki-laki, keturunan", "putra (anak lanang, atmaja)", "Manusia & Jiwa", "Nomina (Nāma)", "put + √trā (penyelamat keluarga)", "Putraḥ kula-dīpaḥ — Putra iku pepadhanging kulawarga."),
        ("पुत्री", "putrī", "putri", "anak perempuan, puteri", "putri (anak wadon, kenya)", "Manusia & Jiwa", "Nomina (Nāma)", "putra + -ī (feminin)", "Putrī gṛhasya lakṣmīḥ — Putri iku cahyaning omah."),
        ("सखा", "sakhā", "sakha", "sahabat karib, teman seperjuangan", "saka / kanca (mitra, sedulur)", "Manusia & Jiwa", "Nomina (Nāma)", "saha + √khyā (berjalan bersama)", "Sakhā āpatsu tiṣṭhati — Sahabat sejati tetep ngancani ing kasusahan."),
        ("नेत्र", "netra", "netra", "mata, indra penglihatan", "netra (mripat, paningal)", "Manusia & Jiwa", "Nomina (Nāma)", "√nī (menuntun pandangan)", "Netrābhyāṃ jagat paśyati — Kanthi mripat manungsa nyawang jagad."),
        ("हस्त", "hasta", "hasta", "tangan, lengan", "hasta / asta (tangan)", "Manusia & Jiwa", "Nomina (Nāma)", "√has / hasta", "Hastena dānaṃ deyam — Menehi amal kanthi tangan iklas."),
        ("पाद", "pāda", "pada", "kaki, langkah, bait syair", "pada (sikil, sampeyan, pada tembang)", "Manusia & Jiwa", "Nomina (Nāma)", "√pad (melangkah)", "Pādābhyāṃ mārgam gacchati — Sikil mlaku ing dalan kang bener."),
        # === 4. Ilmu & Bahasa ===
        ("विद्या", "vidyā", "widya", "ilmu pengetahuan, kebijaksanaan, pelajaran", "widya (kawruh, ngelmu, pamulangan)", "Ilmu & Bahasa", "Nomina (Nāma)", "√vid (mengetahui)", "Vidyā dhanam sarva-dhanāt pradhānam — Kawruh iku bandha paling utama."),
        ("ज्ञान", "jñāna", "jnana", "pengetahuan mendalam, kearifan sejati", "nyana / jnana (pangerten, kawruh batin)", "Ilmu & Bahasa", "Nomina (Nāma)", "√jñā (mengetahui, memahami)", "Jñānena muktiḥ — Kanthi kawruh sejati manungsa oleh kamardikan."),
        ("गुरु", "guru", "guru", "pengajar, pembimbing rohani, mulia", "guru (dwija, pamulang, digugu lan ditiru)", "Ilmu & Bahasa", "Nomina (Nāma)", "√gṝ / guru (berat, agung)", "Gurur brahmā gurur viṣṇuḥ — Guru iku panutan agung."),
        ("शिष्य", "śiṣya", "sisya", "murid, pelajar, penuntut ilmu", "siswa (murid, cantrik)", "Ilmu & Bahasa", "Nomina (Nāma)", "√śās (dididik, diajar)", "Śiṣyaḥ vinayena śikṣate — Siswa sinau kanthi andhap asor."),
        ("भाषा", "bhāṣā", "bhasa", "bahasa, tuturan, ucapan", "basa (basa, wicara)", "Ilmu & Bahasa", "Nomina (Nāma)", "√bhāṣ (berbicara)", "Bhāṣā bhāvānām vāhikā — Basa iku wahana pangrasa lan pikiran."),
        ("अक्षर", "akṣara", "aksara", "huruf, bunyi abadi, tak termusnahkan", "aksara (aksara Jawa, huruf)", "Ilmu & Bahasa", "Nomina (Nāma)", "a- + kṣara (tak binasa)", "Akṣaraṃ brahma paramam — Aksara iku swara kang langgeng."),
        ("शब्द", "śabda", "sabda", "kata, bunyi, firman, ucapan", "sabda (pangandika, tembung)", "Ilmu & Bahasa", "Nomina (Nāma)", "√śabd (bersuara)", "Śabdaḥ pramāṇam — Sabda iku bukti lan pituduh."),
        ("अर्थ", "artha", "artha", "makna, tujuan, kekayaan, manfaat", "arti / arta (teges, makna, dhuwit)", "Ilmu & Bahasa", "Nomina (Nāma)", "√ṛ (mencapai tujuan)", "Arthaḥ śabdasya jīvanam — Teges iku nyawaning tembung."),
        ("शास्त्र", "śāstra", "sastra", "kitab ilmu, ajaran tertulis, kesusastraan", "sastra (kasusastran, serat, kawruh)", "Ilmu & Bahasa", "Nomina (Nāma)", "√śās (mengajar, mengatur)", "Śāstraṃ netram manīṣiṇām — Sastra iku mripating wong wicaksana."),
        ("पुस्तक", "pustaka", "pustaka", "buku, kitab, naskah", "pustaka (buku, serat, layang)", "Ilmu & Bahasa", "Nomina (Nāma)", "pusta (naskah terjilid)", "Pustakaṃ jñānasya kośaḥ — Pustaka iku gudhanging kawruh."),
        ("वाक्", "vāk", "wak", "ucapan, suara, kata-kata", "wak / wacana (guneman, pangucap)", "Ilmu & Bahasa", "Nomina (Nāma)", "√vac (berkata)", "Vāk-bhūṣaṇaṃ bhūṣaṇam — Tembung becik iku rerenggan sejati."),
        ("स्मृति", "smṛti", "smrti", "ingatan, tradisi lisan/tertulis, kesadaran", "smreti / pangeling (pangeling-eling, tradhisi)", "Ilmu & Bahasa", "Nomina (Nāma)", "√smṛ (mengingat)", "Smṛtiḥ anubhava-janyā — Pangeling lair saka pengalaman."),
        ("तर्क", "tarka", "tarka", "logika, penalaran, perenungan", "tarka (panalaran, pangira-ira)", "Ilmu & Bahasa", "Nomina (Nāma)", "√tark (menimbang, menalar)", "Tarkaḥ satya-nirṇaye sahāyaḥ — Panalaran mbantu nemokake kabeneran."),
        ("प्रश्न", "praśna", "prasna", "pertanyaan, penyelidikan", "pitakon / prasna (pitakonan)", "Ilmu & Bahasa", "Nomina (Nāma)", "√prach (bertanya)", "Praśnaḥ jñānasya dvāram — Pitakonan iku lawang kawruh."),
        ("उत्तर", "uttara", "uttara", "jawaban, utara, yang lebih tinggi/luhur", "utara / wangsulan (lor, wangsulan)", "Ilmu & Bahasa", "Nomina (Nāma)", "ud + tara (melampaui, menjawab)", "Uttaraṃ yukti-yuktam — Wangsulan kudu adhedhasar nalar."),
        # === 5. Kepemimpinan & Sosial ===
        ("राजा", "rājā", "raja", "raja, penguasa yang adil dan bersinar", "raja (ratu, nata, prabu)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "√rāj (bersinar, memerintah)", "Rājā prajā-rañjakaḥ — Ratu iku kang gawe tentrem rakyate."),
        ("राज्य", "rājya", "rajya", "kerajaan, negara, pemerintahan", "praja / nagara (kraton, negara)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "rājan (raja)", "Rājyaṃ dharmeṇa pālyate — Negara direksa nganggo darma."),
        ("प्रजा", "prajā", "praja", "rakyat, warga, keturunan", "praja / kawula (rakyat, abdi)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "pra + √jan (dilahirkan)", "Prajā-sukhe sukhaṃ rājñaḥ — Kabagyaning rakyat iku kabagyaning ratu."),
        ("मन्त्री", "mantrī", "mantri", "menteri, penasihat utama raja", "mantri / patih (panasehat, pejabat)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "mantra (nasihat, rencana)", "Mantrī rājyasya stambhaḥ — Mantri iku cagaking negara."),
        ("सेना", "senā", "sena", "pasukan, tentara, barisan prajurit", "sena / wadya bala (prajurit, wadyabala)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "√si (mengikat, memimpin)", "Senāpatir agre gacchati — Senapati mlaku ing ngarep pasukan."),
        ("वीर", "vīra", "wira", "pahlawan, kesatria pemberani", "wira / prawira (satriya, kendel)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "√vīr (berani, perkasa)", "Vīro bhogya vasundharā — Bumi iki kanggo wong kang tatag."),
        ("न्याय", "nyāya", "nyaya", "keadilan, kebenaran hukum, tata cara tepat", "nyaya / adil (kaadilan, paugeran)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "ni + √i (menuju kebenaran)", "Nyāyaḥ sarveṣāṃ samānaḥ — Kaadilan iku padha tumrap kabeh."),
        ("नीति", "nīti", "niti", "kebijakan, tata pemerintahan, etika kepemimpinan", "niti (tatanan, kawicaksanan)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "√nī (memimpin, menuntun)", "Nīti-śāstraṃ rājñāṃ balam — Ilmu niti iku kekuwataning pemimpin."),
        ("राष्ट्र", "rāṣṭra", "rastra", "bangsa, negara, wilayah kedaulatan", "rastra / nuswantara (bangsa, nagari)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "√rāj (memerintah)", "Rāṣṭra-rakṣā paramo dharmaḥ — Njaga bangsa iku darma utama."),
        ("समाज", "samāja", "samaja", "masyarakat, perkumpulan, pergaulan", "masyarakat / pasamuan (bebrayan agung)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "sam + √aj (berkumpul bersama)", "Samāje ekatā āvaśyakī — Ing bebrayan perlu guyub rukun."),
        ("ग्राम", "grāma", "grama", "desa, dusun, perkampungan", "grama (desa, padhepokan)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "√gras / grāma (kumpulan rumah)", "Grāmaḥ rāṣṭrasya mūlam — Desa iku oyoting negara."),
        ("नगर", "nagara", "nagara", "kota, pusat peradaban, negeri", "nagara / kutha (negara, praja)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "naga (bangunan tinggi)", "Nagaraṃ śilpa-samṛddham — Kutha iku sugih kabudayan."),
        ("गृह", "gṛha", "grha", "rumah, tempat tinggal, keluarga", "griya (omah, dalem)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "√grah (menerima, menaungi)", "Gṛhaṃ śānteḥ niketanam — Omah iku papaning katentreman."),
        ("अतिथि", "atithi", "atithi", "tamu yang datang tanpa janji, tamu terhormat", "tamu / dhayoh (tetamu)", "Kepemimpinan & Sosial", "Nomina (Nāma)", "a- + tithi (tanpa tanggal tetap)", "Atithi devo bhava — Ngajeni tamu kaya ngajeni tamu agung."),
        # === 6. Sifat & Keadaan ===
        ("सुन्दर", "sundara", "sundara", "indah, elok, menawan", "sundara / endah (ayu, bagus, endah)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "su + √nṛ / √dṛ (baik dipandang)", "Sundaraṃ satyaṃ śivam — Kaendahan sejati manunggal karo kabeneran."),
        ("महत्", "mahat", "mahat", "besar, agung, mulia", "maha (agung, gedhe, luhur)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "√mah (agung, mulia)", "Mahatāṃ caritaṃ pavitram — Lelakone wong agung iku suci."),
        ("उत्तम", "uttama", "uttama", "terbaik, paling utama, unggul", "utama (linuwih, pinunjul)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "ud + -tama (superlatif)", "Uttamo dāna-śīlaḥ — Wong kang utama seneng weweh."),
        ("शुद्ध", "śuddha", "suddha", "suci, murni, bersih tanpa noda", "suddha / suci (resik, murni)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "√śudh (membersihkan)", "Śuddha-manaḥ sukhaṃ labhate — Ati kang resik nemu kabagyan."),
        ("पवित्र", "pavitra", "pawitra", "suci, menyucikan, keramat", "pawitra (suci, resik batin)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "√pū (menyucikan)", "Pavitraṃ gaṅgā-jalam — Banyu suci kang ngresiki ati."),
        ("स्थिर", "sthira", "sthira", "kokoh, stabil, teguh, tetap", "stira / santosa (jejeg, kukuh)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "√sthā (berdiri teguh)", "Sthira-buddhiḥ na muhyati — Pikiran kang jejeg ora gampang bingung."),
        ("तेजस्", "tejas", "tejas", "cahaya wibawa, semangat membara, ketajaman", "teja (cahya, prabawa, wibawa)", "Sifat & Keadaan", "Nomina (Nāma)", "√tij (tajam, bersinar)", "Tejasvī nāvadhītam astu — Muga pasinaon kita sumunar."),
        ("बल", "bala", "bala", "kekuatan, tenaga, daya", "bala (kekuwatan, daya, wadyabala)", "Sifat & Keadaan", "Nomina (Nāma)", "√bal (kuat, hidup)", "Balaṃ vidyayā vardhate — Kekuwatan mundhak amarga kawruh."),
        ("सुख", "sukha", "sukha", "kebahagiaan, kesenangan, kemudahan", "suka (bungah, seneng, bagya)", "Sifat & Keadaan", "Nomina (Nāma)", "su + kha (ruang yang baik)", "Sukhaṃ dharmāt prajāyate — Kabagyan lair saka tumindak darma."),
        ("दुःख", "duḥkha", "duhkha", "kesedihan, penderitaan, duka", "duka (susah, sedhih, prihatin)", "Sifat & Keadaan", "Nomina (Nāma)", "dus + kha (ruang sempit/sulit)", "Duḥkheṣv anudvigna-manāḥ — Tetep tatag nalika ngadhepi susah."),
        ("नव", "nava", "nawa", "baru, segar; juga angka sembilan", "nawa (anyar; angka sanga)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "√nu (baru)", "Nava-varṣaṃ śubhaṃ bhavatu — Muga taun anyar nggawa berkah."),
        ("पुराण", "purāṇa", "purana", "kuno, purba, kisah sejarah masa lampau", "purana / kuna (lawas, jaman biyen)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "purā (dahulu kala)", "Purāṇam itihāsa-yuktam — Crita kuna kebak piwulang."),
        ("पूर्ण", "pūrṇa", "purna", "penuh, lengkap, sempurna", "purna (rampung, pepak, sampurna)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "√pṝ (memenuhi)", "Pūrṇaṃ adaḥ pūrṇaṃ idam — Kabeh mau sampurna lan pepak."),
        ("शून्य", "śūnya", "sunya", "kosong, hening, nol", "sunya / suwung (sepi, nol)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "śūna (kosong)", "Śūnyatā śānteḥ dvāram — Kaheningan iku lawang katentreman."),
        ("अमर", "amara", "amara", "abadi, tak mati-mati, kekal", "amara (langgeng, ora bisa mati)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "a- + √mṛ (tidak mati)", "Amaraṃ kāvyaṃ kaveḥ — Karya sastra luhur tetep langgeng."),
        ("शुभ", "śubha", "subha", "baik, membawa berkah, cerah, mulia", "subha / rahayu (becik, raharja)", "Sifat & Keadaan", "Adjektiva (Viśeṣaṇa)", "√śubh (bersinar indah)", "Śubhaṃ bhavatu sarvadā — Muga tansah pinaringan rahayu."),
        # === 7. Angka & Waktu (Candrasengkala) ===
        ("एक", "eka", "eka", "satu, tunggal, esa", "eka (siji, sawiji, watak 1 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "eka", "Ekaṃ sad viprā bahudhā vadanti — Kebenaran iku siji, disebut kanthi maneka warna."),
        ("द्वि", "dvi", "dwi", "dua, sepasang, ganda", "dwi (loro, kalih, watak 2 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "dvi", "Dvi-bhāṣā-jñaḥ — Wong kang nguwasani rong basa."),
        ("त्रि", "tri", "tri", "tiga", "tri (telu, tiga, watak 3 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "tri", "Tri-kāla-jñaḥ — Mangerteni jaman biyen, saiki, lan sesuk."),
        ("चतुर्", "catur", "catur", "empat", "catur (papat, sekawan, watak 4 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "catur", "Catur-veda — Sekawan kitab kawruh utama."),
        ("पञ्च", "pañca", "panca", "lima", "panca (lima, gangsal, watak 5 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "pañcan", "Pañca-mahā-bhūta — Lima unsur alam: bumi, banyu, geni, angin, akasa."),
        ("षष्", "ṣaṣ", "sad", "enam", "sad (enem, watak 6 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "ṣaṣ", "Ṣaḍ-ṛtu — Enem mangsa ing sataun."),
        ("सप्त", "sapta", "sapta", "tujuh", "sapta (pitu, watak 7 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "saptan", "Sapta-ṛṣi — Pitu resi pinunjul."),
        ("अष्ट", "aṣṭa", "asta", "delapan", "asta (wolu, watak 8 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "aṣṭan", "Aṣṭa-brata — Wolu laku utama kepemimpinan Jawa."),
        ("नव", "nava", "nawa", "sembilan", "nawa (sanga, watak 9 ing sengkala)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "navan", "Nava-ratna — Sanga sesotya mulya."),
        ("दश", "daśa", "dasa", "sepuluh", "dasa (sepuluh, sedasa)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "daśan", "Daśa-bala — Sepuluh kekuwatan."),
        ("शत", "śata", "sata", "seratus", "sata (satus)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "śata", "Śata-varṣaṃ jīva — Muga urip satus taun."),
        ("सहस्र", "sahasra", "sahasra", "seribu", "sahasra (sewu)", "Angka & Waktu", "Numeralia (Saṃkhyā)", "sahasra", "Sahasra-raśmiḥ sūryaḥ — Surya kanthi ewonan sorot."),
        ("काल", "kāla", "kala", "waktu, masa, zaman", "kala (wektu, mangsa, jaman)", "Angka & Waktu", "Nomina (Nāma)", "√kal (menghitung waktu)", "Kālaḥ sarvaṃ pacati — Wektu ngowahi lan matengake samubarang."),
        ("दिन", "dina", "dina", "hari, siang hari", "dina (dinten, rina)", "Angka & Waktu", "Nomina (Nāma)", "√dī (bersinar)", "Dinaṃ śubha-karmaṇā ārabhet — Miwiti dina nganggo tumindak becik."),
        ("रात्रि", "rātri", "ratri", "malam hari", "ratri (wengi, dalu)", "Angka & Waktu", "Nomina (Nāma)", "√rā (beristirahat)", "Rātriḥ viśrāma-kālaḥ — Wengi iku wektu ngaso."),
        ("वर्ष", "varṣa", "warsa", "tahun, musim hujan", "warsa (taun)", "Angka & Waktu", "Nomina (Nāma)", "√vṛṣ (hujan tahunan)", "Varṣa-prati-varṣam — Saka taun menyang taun."),
        ("युग", "yuga", "yuga", "zaman besar, era kosmis, pasangan", "yuga (jaman, keturunan)", "Angka & Waktu", "Nomina (Nāma)", "√yuj (menghubungkan)", "Kṛta-yugaṃ satya-pradhānam — Jaman Kerta ngutamakake kabeneran."),
        # === 8. Seni & Budaya ===
        ("कला", "kalā", "kala", "seni, keterampilan halus, bagian kecil", "kala / kagunan (seni, kaprigelan)", "Seni & Budaya", "Nomina (Nāma)", "√kal (membentuk, menghitung)", "Kalā jīvanaṃ sarasaṃ karoti — Seni gawe urip luwih endah."),
        ("संगीत", "saṃgīta", "sangita", "musik, seni suara dan irama terpadu", "gita / gendhing (tembang, irama)", "Seni & Budaya", "Nomina (Nāma)", "sam + √gai (bernyanyi bersama)", "Saṃgītaṃ hṛdayaṃ harati — Tembang endah nyenengake ati."),
        ("नृत्य", "nṛtya", "nrtya", "tari, seni gerak ekspresif", "beksa / tari (joged, beksan)", "Seni & Budaya", "Nomina (Nāma)", "√nṛt (menari)", "Nṛtyaṃ bhāva-prakāśanam — Tari iku ungkapan rasa."),
        ("नाट्य", "nāṭya", "natya", "drama, seni pertunjukan teater", "natya / lakon (sandiwara, wayang)", "Seni & Budaya", "Nomina (Nāma)", "√naṭ (berperan, menari)", "Nāṭyaṃ loka-vṛttānukaraṇam — Lakon iku kaca benggala urip."),
        ("काव्य", "kāvya", "kawya", "puisi indah, karya sastra puitis", "kakawin / tembang (puisi Jawa Kuna)", "Seni & Budaya", "Nomina (Nāma)", "kavi (penyair)", "Kāvyaṃ yaśase arthakṛte — Kakawin nglairake kaluhuran."),
        ("कवि", "kavi", "kawi", "penyair, pujangga bijaksana", "kawi / pujangga (basa Kawi, pujangga)", "Seni & Budaya", "Nomina (Nāma)", "√ku / kavi (melihat jauh, menggubah)", "Kaviḥ krānta-darśī — Pujangga bisa nyawang ngluwihi jaman."),
        ("शिल्प", "śilpa", "silpa", "seni pahat, arsitektur, kerajinan", "silpa / ukir (tatahan, arsitektur candhi)", "Seni & Budaya", "Nomina (Nāma)", "√śilp (mengukir, merancang)", "Śilpa-śāstraṃ mandire dṛśyate — Seni ukir katon ing candhi."),
        ("मन्दिर", "mandira", "mandira", "candi, kuil suci, balai agung", "mandira / candhi (papan suci, pendhapa)", "Seni & Budaya", "Nomina (Nāma)", "√mand (menetap, bersukacita)", "Mandiraṃ śānti-sthānam — Candhi iku papan katentreman."),
        ("रत्न", "ratna", "ratna", "permata, mutiara, sesuatu yang paling berharga", "ratna / retna (sesotya, intan)", "Seni & Budaya", "Nomina (Nāma)", "√ram (menyenangkan)", "Ratnaṃ guṇena jñāyate — Sesotya dikenal saka mutune."),
        ("सुवर्ण", "suvarṇa", "suwarna", "emas murni, warna keemasan yang indah", "suwarna (emas, kencana)", "Seni & Budaya", "Nomina (Nāma)", "su + varṇa (warna indah)", "Suvarṇaṃ agninā parīkṣyate — Emas diuji nganggo geni."),
        ("मङ्गल", "maṅgala", "manggala", "keberuntungan, doa pembuka, berkah", "manggala (pambuka, berkah, pangarep)", "Seni & Budaya", "Nomina (Nāma)", "√maṅg (membawa berkah)", "Maṅgalācaraṇena kāryam ārabhet — Miwiti karya kanthi donga manggala."),
        ("उत्सव", "utsava", "utsawa", "perayaan, festival, pesta sukacita", "utsawa (pahargyan, riyaya)", "Seni & Budaya", "Nomina (Nāma)", "ud + √sū (membangkitkan sukacita)", "Utsavaḥ janānānandayati — Pahargyan nyenengake warga."),
        # === Tambahan Penting (Verba/Akar & Partikel) ===
        ("भू", "bhū", "bhu", "menjadi, ada, tumbuh, berlangsung", "bhu / dadi (ana, dumadi)", "Filsafat & Etika", "Verba / Akar (Dhātu)", "√bhū (akar kata: ada)", "Bhavatu sabba-maṅgalam — Muga kabeh pinaringan berkah."),
        ("गम्", "gam", "gam", "pergi, berjalan, menuju", "gama / mlaku (lunga, tumuju)", "Alam & Kosmos", "Verba / Akar (Dhātu)", "√gam (akar kata: pergi)", "Charaiveti caraiveti, gaccha agre — Terus mlaku maju."),
        ("दा", "dā", "da", "memberi, menganugerahkan", "dana / weweh (menehi)", "Filsafat & Etika", "Verba / Akar (Dhātu)", "√dā (akar kata: memberi)", "Dadāti iti dātā — Kang menehi diarani dermawan."),
        ("ज्ञा", "jñā", "jna", "mengetahui, memahami, mengenal", "nyana / ngerti (weruh, mangerti)", "Ilmu & Bahasa", "Verba / Akar (Dhātu)", "√jñā (akar kata: tahu)", "Jānāti satyam — Mangerteni kabeneran."),
        ("पठ्", "paṭh", "path", "membaca, melafalkan, mempelajari", "paca / maca (sinau, maca)", "Ilmu & Bahasa", "Verba / Akar (Dhātu)", "√paṭh (akar kata: membaca)", "Paṭhati śāstram — Maca kitab kawruh."),
        ("लिख्", "likh", "likh", "menulis, menggoreskan huruf", "tulis / nulis (nyerat)", "Ilmu & Bahasa", "Verba / Akar (Dhātu)", "√likh (akar kata: menulis)", "Likhati akṣaram — Nulis aksara."),
        ("स्मृ", "smṛ", "smr", "mengingat, mengenang, merenungkan", "eling / ngelingi (kengetan)", "Manusia & Jiwa", "Verba / Akar (Dhātu)", "√smṛ (akar kata: ingat)", "Smarati gurum — Ngelingi piwulang guru."),
        ("रक्ष्", "rakṣ", "raks", "melindungi, menjaga, memelihara", "reksa / ngreksa (njaga, ngayomi)", "Kepemimpinan & Sosial", "Verba / Akar (Dhātu)", "√rakṣ (akar kata: menjaga)", "Rakṣati prajām — Ngreksa lan ngayomi rakyat."),
        ("सु", "su", "su", "baik, indah, mudah, sangat (prefiks)", "su- (becik, endah, contone: sujana, sugeng)", "Sifat & Keadaan", "Partikel / Prefiks", "prefiks su-", "Su-jana — Wong kang becik budine."),
        ("अ", "a / an", "a", "tidak, tanpa, bukan (prefiks negasi)", "a- / an- (ora, tanpa, contone: ananta, amerta)", "Ilmu & Bahasa", "Partikel / Prefiks", "prefiks a-/an-", "A-nanta — Tanpa wates."),
        ("सह", "saha", "saha", "bersama dengan, serta", "saha (karo, bebarengan)", "Ilmu & Bahasa", "Partikel / Prefiks", "saha (indeklinabel)", "Saha nāvavatu — Muga kita direksa bebarengan."),
        ("नमस्", "namas", "namas", "penghormatan, sembah sujud, salam takzim", "namas / sembah (pakurmatan, namaste)", "Filsafat & Etika", "Partikel / Prefiks", "√nam (menunduk hormat)", "Namaste — Sembah pakurmatan marang cahya suci ing sliramu."),
        ("जगत्", "jagat", "jagat", "dunia, alam semesta yang terus bergerak", "jagad (donya, alam semesta)", "Alam & Kosmos", "Nomina (Nāma)", "√gam (bergerak dinamis)", "Jagat sarvaṃ parivartate — Jagad tansah owah gingsir."),
        ("अमृत", "amṛta", "amrta", "nektar keabadian, air kehidupan, abadi", "amerta / tirta amerta (banyu panguripan)", "Filsafat & Etika", "Nomina (Nāma)", "a- + mṛta (tanpa kematian)", "Amṛtaṃ tu vidyā — Kawruh iku banyu panguripan sejati."),
        ("चक्र", "cakra", "cakra", "roda, lingkaran, pusaran energi, senjata cakra", "cakra (rodha, senjata cakra Wisnu)", "Alam & Kosmos", "Nomina (Nāma)", "√car (berputar, bergerak)", "Kāla-cakraṃ bhramati — Rodha wektu tansah muter."),
        ("पद्म", "padma", "padma", "bunga teratai suci, simbol kesucian", "padma / tunjung (kembang trate)", "Seni & Budaya", "Nomina (Nāma)", "padma", "Padma-patraṃ iva jale — Kaya godhong trate ing banyu, suci tanpa cacat."),
        ("गरुड", "garuḍa", "garuda", "burung garuda agung, lambang keberanian", "garuda (manuk garudha, wahana Wisnu)", "Seni & Budaya", "Nomina (Nāma)", "gṛ + uḍ (bersayap perkasa)", "Garuḍaḥ pakṣi-rājaḥ — Garudha iku ratuning manuk."),
        ("गज", "gaja", "gaja", "gajah, simbol kekuatan dan kebijaksanaan", "gajah / liman (gajah)", "Alam & Kosmos", "Nomina (Nāma)", "√garj (menderu)", "Gajaḥ balavān paśuḥ — Gajah iku kewan kang rosa."),
        ("सिंह", "siṃha", "simha", "singa, raja hutan, lambang keberanian", "singa (singa, ratuning kewan)", "Alam & Kosmos", "Nomina (Nāma)", "√hiṃs / siṃha", "Siṃhaḥ nirbhayaḥ — Singa iku tanpa rasa wedi."),
        ("स्वस्ति", "svasti", "swasti", "kesejahteraan, keselamatan, salam bahagia", "swasti (raharja, slamet, kasugengan)", "Filsafat & Etika", "Nomina (Nāma)", "su + asti (keadaan baik)", "Svasti prajābhyaḥ — Muga rakyat tansah raharja."),
    ]
    return tuple(
        SanskritEntry(id=idx, devanagari=d, iast=i, latin=l, arti_indonesia=arti, serapan_jawa=jawa, kategori=kat, kelas_kata=kls, akar_kata=akar, contoh_kalimat=cth)
        for idx, (d, i, l, arti, jawa, kat, kls, akar, cth) in enumerate(raw_entries, start=1)
    )


SANSKRIT_CORPUS: tuple[SanskritEntry, ...] = _build_corpus()
_CORPUS_BY_ID: dict[int, SanskritEntry] = {entry.id: entry for entry in SANSKRIT_CORPUS}


def _score_entry(entry: SanskritEntry, needle: str, raw_query: str) -> int | None:
    """Return relevance rank (smaller is better), or None if not matched."""
    if not needle:
        return 0

    fields = (
        normalize_sanskrit_text(entry.iast),
        normalize_sanskrit_text(entry.latin),
        normalize_sanskrit_text(entry.arti_indonesia),
        normalize_sanskrit_text(entry.serapan_jawa),
        normalize_sanskrit_text(entry.akar_kata),
        normalize_sanskrit_text(entry.contoh_kalimat),
    )

    if raw_query in entry.devanagari:
        return 0 if entry.devanagari == raw_query else 1
    if fields[0] == needle or fields[1] == needle:
        return 0
    if fields[0].startswith(needle) or fields[1].startswith(needle):
        return 1
    if any(needle == field for field in fields[2:]):
        return 2
    if any(field.startswith(needle) for field in fields[2:]):
        return 3
    if any(needle in field for field in fields):
        return 4
    return None


def search_sanskrit(
    q: str | None = None,
    kategori: str | None = None,
    kelas_kata: str | None = None,
    page: int = 1,
    limit: int = 12,
) -> dict:
    """Search, filter, rank, and paginate the Sanskrit dictionary corpus."""
    raw_query = (q or "").strip()
    needle = normalize_sanskrit_text(raw_query) if raw_query else ""
    cat_filter = kategori.strip() if kategori and kategori.strip() else None
    class_filter = kelas_kata.strip() if kelas_kata and kelas_kata.strip() else None

    matched: list[tuple[int, SanskritEntry]] = []
    for entry in SANSKRIT_CORPUS:
        if cat_filter and entry.kategori.lower() != cat_filter.lower():
            continue
        if class_filter and entry.kelas_kata.lower() != class_filter.lower():
            continue
        score = _score_entry(entry, needle, raw_query)
        if score is not None:
            matched.append((score, entry))

    matched.sort(key=lambda pair: (pair[0], pair[1].latin, pair[1].id))
    total = len(matched)
    start = (page - 1) * limit
    end = start + limit
    page_items = [entry.to_dict() for _, entry in matched[start:end]]

    return {
        "status": "success",
        "total": total,
        "page": page,
        "limit": limit,
        "has_next": end < total,
        "data": page_items,
    }


def get_sanskrit_entry(entry_id: int) -> dict | None:
    """Return a single Sanskrit entry by ID, or None if not found."""
    entry = _CORPUS_BY_ID.get(entry_id)
    return entry.to_dict() if entry is not None else None


def get_sanskrit_categories() -> dict:
    """Return all Sanskrit categories with entry counts and word classes."""
    counts: dict[str, int] = {cat: 0 for cat in SANSKRIT_CATEGORIES}
    for entry in SANSKRIT_CORPUS:
        counts[entry.kategori] = counts.get(entry.kategori, 0) + 1
    return {
        "status": "success",
        "total_entries": len(SANSKRIT_CORPUS),
        "categories": [{"name": cat, "count": counts.get(cat, 0)} for cat in SANSKRIT_CATEGORIES],
        "word_classes": list(SANSKRIT_WORD_CLASSES),
    }
