# Kooxda Wakiillada Soomaaliyeed (Somali Agent Team)

**Hal qof. Koox dhan.**
*Qof kaliya. Koox wakiillo oo dhan.*

**Soo dejiso, ka jawaab shan su'aalood, AI-ga aad hore u isticmaashaa wuxuu joojin doonaa inuu sheeko ahaado, wuxuuna noqon doonaa koox qorshaysa, dhista, shaqadeeda hubisa, xusuusata, oo barata.**

Hal sheeko oo AI ah way ku jawaabtaa. *Koox* se way kuu shaqaysaa: iskuduwe qorsheeya, dhise sameeya, hubiye fiiriya — iyo, markaad furto, baare xaqiijiya, bangiye lacagta ilaaliya, macallin *adiga* kaa dhiga mid wanaagsan, iyo kuwo kale. Dhammaan waxay wadaagaan hal xusuus. Dhammaanna waxay ka bartaan khaladaadkooda.

Repo-gani wuxuu ku siinayaa kooxdaas, Soomaali ama Ingiriisi, oo ku dhex shaqaynaysa wakiilka shirkadda AI **laftiisa** — Codex, Claude Code ama Antigravity — ama, kumbuyuutar la'aan gebi ahaanba, barnaamijka sheekada bilaashka ah ee taleefankaaga ku jira.

> 🎬 **Demo:** duubis 60 ilbiriqsi ah oo rakibid dhab ah iyo hawl dhab ah ayaa halkan istaaga. Duubistiisu waa wax-ku-biirin koowaad oo qumman — eeg `docs/GOOD-FIRST-ISSUES.so.md`, hawsha 12.

```
        ADIGA
          |
   +------v------+        wuu qorsheeyaa, shaqada wuu qaybiyaa,
   |  ISKUDUWE   |        warbixintana wuu kuu soo celiyaa
   +--+---+---+--+
      |   |   |
  +---v+ +v---v--+ +--------+
  |DHISAHA| |HUBIYE| |MACALLIN|   ... + BAARE, QORAALE,
  +---+--+ +--+---+ +---+----+       RAADIYE, BANGIYE, WAARDIYE
      |       |        |
   +--v-------v--------v---+
   |   XUSUUS WADAAG ah     |  MEMORY.md - qoraallada maalinlaha -
   |   WAREEGGA BARASHADA   |  dadka - hadafyada
   +------------------------+  khalad kasta wuxuu noqdaa cashir qoran
```

## Bilaash ku bilow, ama lacag ku bilow — si daacad ah

| Hab | Kharashkiisu | Waxaad helayso | Xadka, si cad loo sheegay |
|---|---|---|---|
| **Bulsho (taleefan)** | $0 | Dhaqanka kooxda oo ku jira barnaamijka sheekada bilaashka ah ee taleefankaaga, xirmooyin qoraal (`community-mode/`) | Gacan: hal fayl xusuus ayaad sheekooyinka dhexdooda qaaddaa; waxba ma shaqeeyo markuu barnaamijku xiran yahay |
| **Horumariye (waddooyin bilaash)** | $0 | Kooxda dhabta ah oo faylal ah, oo uu socodsiiyo Codex oo akoon ChatGPT bilaash ah leh, Antigravity (akoon Google oo bilaash ah), ama Gemini CLI oo leh fure API oo bilaash ah | Xad fudud: Codex-ga bilaashka ahi waa xadidan yahay, desktop keliya yahay, Codex Cloud-na ma laha; furaha Gemini ee bilaashka ahi waa 250 codsi maalintii noocyada Flash |
| **Buuxa (qorshe lacag leh)** | Qorshahaaga jira (tusaale ChatGPT Plus, Claude Pro/Max) | Isla kooxda oo xad buuxa leh, noocyada ugu xooggan, dusho kasta (CLI, IDE, web, cloud) | Xadka isticmaalka qorshahaagu wali wuu jiraa — lacagtu waa meel, ma aha aan-xad-lahayn |

Faahfaahin buuxda oo ilo leh: `docs/FREE-PATH.so.md`. Xirmada ku xeeran kooxda (martigelin, database-yo) sidoo kale waxay noqon kartaa $0 — eeg `docs/FREE-TIER-GUIDE.so.md`.

## Maxaad helaysaa

- **Koox ku bilaabata cabbirka saxda ah** — rakibiddu waxay caadiyan bixisaa **liiska Lite** (Iskuduwe, Dhise, Hubiye): qorshee, samee, hubi. Hal jawaab ayaa furaya **9-ka door oo buuxa**: + Baare, Qoraale, Raadiye, Bangiye, Waardiye, iyo **Macallin**, macallin ku baraya koodhka Soomaali ama Ingiriisi.
- **Loo dhisay qalabka dhab ahaan akoonkaaga ku shaqeeya** — rakibiddu waxay ka samaysaa hal il `AGENTS.md` (Codex), `CLAUDE.md` + `.claude/agents/` (Claude Code), ama `GEMINI.md` (Antigravity/Gemini). Rukhsad sheeko ma gasho barnaamijyo dhinac saddexaad ah sida fure API, markaa xirmadani isma dhigayso inay gasho. MausBot iyo Hermes waxay ku sii jiraan xirmooyin **ikhtiyaar ah oo horumarsan** oo ku jira `platforms/`.
- **Nidaam xusuuseed oo sirtu caadi tahay** — kooxdaadu waxay xusuusataa dadka, hadafyada, go'aannada iyo shaqadii shalay, xeerar adag hoostooda (marnaba ha diiwaangelin magac, tiro ama taariikh la maleeyay). Rakibiddu sidoo kale waxay faylka xusuusta ka fogaysaa git, waxayna kuugu digaysaa, laba luuqadoodba, inaadan marnaba daabacin.
- **Wareeg barasho** — khalad kastaa wuxuu noqdaa cashir qoran; dib-u-eegis toddobaadle ahi cashirrada waxay u beddeshaa xeerar. Kooxdaada bisha saddexaad way ka caqli badan tahay ta toddobaadka koowaad.
- **Hawlo, ma aha mashiinno keliya** — waddooyin diyaar ah oo leh xad dhammaad oo la taaban karo: dhiso websaytkaaga koowaad, Python baro 7 maalmood, khalad hagaaji, websaytkaaga turjun, portfolio GitHub dhiso. Iyo **hage 7-da maalmood ee koowaad** (`docs/FIRST-7-DAYS.so.md`).
- **Xirfado Soomaali-hore** — beddele erayada-tirooyinka Soomaaliga oo shaqaynaya oo la tijaabiyay; qaamuus farsamo oo leh hal eray Soomaali oo go'an fikrad kasta; xirfad lacag-moobiil oo **mock** ah (socodka EVC Plus / Zaad / Sahal, si ammaan ah loo tababaray — si cad mock loo calaamadeeyay, "API dadweyne" oo been ah ma jiro); hubin miisaan-xog oo hooseeya si bogaggaagu ugu furmaan xog moobiil oo qaali ah; baaris hubin-xaqiiqo leh; turjumid; aasaaska miisaaniyadda.
- **Dhaqtar** — `setup/doctor.py` wuxuu hubiyaa rakibiddaada (habayn, faylasha wakiillada, xusuus, sir) wuxuuna daabacaa hagaajinta saxda ah ee wax kasta oo khaldan, Ingiriisi iyo Soomaali.
- **Laba luuqadood meel kasta** — dukumenti kasta oo weyn wuxuu ku jiraa Ingiriisi iyo Soomaali, `scripts/check_parity.py`-na mataanaha ayuu ka ilaaliyaa inay kala fogaadaan.

## Bilow degdeg ah

**Kumbuyuutar** (hal fayl oo Python ah — isku mid Windows, Mac, Linux, Termux):

```bash
git clone https://github.com/rashka33/somali-agent-team.git
cd somali-agent-team
python3 setup/setup.py
```

Shan su'aalood: qalabkaaga, luuqaddaada, Lite ama Full, magacaaga iyo ujeeddadaada. Rakibuhu wuxuu abuuraa galka kooxda oo habaynta xusuusta iyo wareegga barashadu shidan yihiin.

1. **Rakibiddu way gudubtay:** ka socodsii `python3 setup/doctor.py` galka xirmada bilowga. Wuxuu hubiyaa faylasha iyo habaynta; ma tijaabiyo gelitaanka akoonka ama shaqada AI-ga.
2. **Hawsha koowaad way gudubtay:** qalabkaaga AI ku fur galka kooxda, kadibna raac [hawsha koowaad](docs/FIRST-MISSION.so.md). Xaqiiji bogga dukaanka ee Soomaaliga lagu kaydiyey iyo waxa Hubiyuhu eegay ka hor intaadan odhan hawshu way gudubtay.

**Taleefan keliya:** fur `docs/QUICKSTART_NO_CODE.so.md` — tijaabo 60 ilbiriqsi ah oo fikradda kooxda, kadibna xirmooyinka taleefanka oo buuxa oo ku jira `community-mode/`.

## Qoraallada daacadda (kuwa v1 laga hayay, meeshii v1 ku khaldanaa la saxay)

- **Repo-gani waa bilaash. AI-gu waa freemium.** Waxaad ku bilaabi kartaa $0 waddooyinka bilaashka ah ee la xaqiijiyay ee `docs/FREE-PATH.so.md`, xadkooda dhabta ah gudahooda. Qorshe lacag leh wuxuu iibsadaa meel, ma aha gelid.
- **Rukhsadyadu ma aha furayaal API.** Qorshahaaga ChatGPT/Claude/Gemini wuxuu galaa wakiilka shirkaddaas laftiisa. Ma galo barnaamijyo wakiillo oo dhinac saddexaad ah, xirmadani marnaba si kale kuuma sheegi doonto.
- **Waardiyuhu waa tilmaan, ma aha quful.** Awoodda joojinta dhabta ahi waa su'aalaha oggolaanshaha ee qalabkaaga — shidan hay, marnabana wakiil ha u oggolaan inuu amarro socodsiiyo iyagoon la arag.

## Heer sare, bilowga hore

Habbayn eber ah weli waxay ku siisaa habaynta ugu xooggan ee aan naqaan sida loo diro: kooxda Lite (ama Full, hal jawaab u jirta), xusuus SHIDAN, wareeg barasho SHIDAN, Hubiyuhu wax kasta fiirinaya ka hor intaysan ku gaarin, baaris ku dhammaanaysa hubin xaqiiqo, iyo xeerarka Waardiyaha — diris, daabacaad, kharash iyo tirtir waxay sugaan hadalkaaga. Wax beddel marka dambe, markaad ogaato waxaad rabto. Kuma qasbanid.

## Khariidadda repo-ga

| Fayl | Waxa ku jira |
|---|---|
| `setup/` | `setup.py` (rakibaha), `doctor.py` (hubinta caafimaadka), `setup.sh` (duub khafiif ah) |
| `providers/` | Hagayaasha xiriirka: ChatGPT/Codex, Claude Code, Gemini/Antigravity (EN + SO) |
| `agents/` | 9-ka qeexid door (EN + SO) |
| `community-mode/` | Habka taleefanka: xirmooyin qoraal oo ChatGPT, Claude Projects, Gemini Gems + habka faylka xusuusta (EN + SO) |
| `missions/` | Shan hawlood oo diyaar ah oo leh xado dhammaad (EN + SO) |
| `memory/` | Qaababka xusuusta + hagaha xusuusta (oo leh xeerarka sirta) |
| `learning/` | Qoraalka cashirrada, caadada dib-u-eegista toddobaadlaha, AGENTS.md bilow ah |
| `skills/` | Beddelaha erayada-tirooyinka, qaamuus, lacag-moobiil (mock), hubinta miisaan-xogga hooseeya, baaris, turjumid, nuxur, hubinta koodka, miisaaniyad |
| `platforms/` | Xirmooyinka MausBot iyo Hermes — **ikhtiyaar / horumarsan** (EN + SO) |
| `examples/` | Hal hawl oo buuxda oo kooxda la mariyay, bilow ilaa dhammaad |
| `docs/` | Waddada bilaashka, hagaha heerka bilaashka, bilow degdeg ah, 7-da maalmood ee koowaad, hawlo bilow oo wanaagsan, FAQ (EN + SO) |
| `scripts/` | `check_parity.py` — hubiyaha qaabka laba-luuqadoodka |

## Ruqsad

MIT — eeg `LICENSE`. Isticmaal, turjun, ganacsi ku dhis.

## Wax ku biirin

Eeg `CONTRIBUTING.so.md`. Turjumido, xirfado cusub, bilowyo wanaagsan iyo demo-yo la duubay dhammaan waa la soo dhowaynayaa — `docs/GOOD-FIRST-ISSUES.so.md` waxay taxaysaa meesha laga bilaabo.
