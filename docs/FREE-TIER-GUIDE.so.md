# Hagaha Heerka Bilaashka — ka dhis Soomaaliya kaar shisheeye la'aan

Dhibaatada ugu soo noqnoqda ee bulshadu waa xirfad ma aha. Waa waddooyinka: heerar bilaash ah oo dhaca, iyo qalab lacag leh oo u baahan kaar bangi oo shisheeye. Hagahani waa xirmada badbaadada — waxa si dhab ah bilaash u shaqeeya, waxa dhaca, iyo waxa aanad wax qaali ah saarin.

*Qiimayaasha iyo xadadku badanaa way isbeddelaan. Wax kasta oo hoose waxaa lagu hubiyay bogagga adeeg-bixiyeyaasha laftooda dhammaadkii 2026 — dib u hubi ka hor inta aadan wax muhiim ah ku dhisin xad.*

## Xeerarka dahabiga ah

1. **Xogtaada kaliya marnaba ha ku hayn heer bilaash ah oo dhacaya.** Haddii database-ku 30 maalmood ku baaba'i karo, mashruucaagu wuxuu ku nool yahay waqti amaah ah.
2. **"Bilaash" kaar u baahan adiga bilaash kuu ma aha** haddii aadan kaarkaas heli karin. Dooro heerarka kaar la'aanta ah.
3. **Static marka hore, server ka dib.** Bog static ah (faylal HTML) waa bilaash weligiis martigeliyeyaal dhowr ah. Server u gaar oo keliya markaad si dhab ah u baahan tahay.

## Martigelinta — bogag iyo barnaamijyo

| Qalab | Heer bilaash | Kaar ma u baahan yahay? | Ka digtoonow |
|---|---|---|---|
| **Cloudflare Pages** | Deeqsinimo leh, bogaggu way taagnaadaan | Maya | Doorashada ugu fiican ee bogagga degdegga ah iyo barnaamijyada static-ga ah |
| **GitHub Pages** | Bilaash repo-yada dadweynaha | Maya | Static oo keliya; koodhkaagu waa dadweyne |
| **Netlify** | Heer bilaash oo xad bille leh | Maya | Bogagga yaryar way u fiican tahay; xadka daqiiqadaha dhismaha fiiri |
| **Vercel** | Heer "hobby" bilaash ah | Maya | Mashruucyada shakhsi; isticmaal ganacsi wuxuu u baahan yahay lacag |
| **Render** | Adeegyo web iyo Postgres bilaash | Maya | ⚠️ **Postgres-ka bilaashka ah waa la tirtiraa 30 maalmood ka dib.** Adeegyada web ee bilaashka ahi way seexdaan markay madhan yihiin. Tijaabooyin oo keliya — xogtaada dhabta ah marnaba |
| **Hugging Face Spaces** | Spaces CPU bilaash ah | Maya | Bandhigyada AI iyo qalabka yaryar way u fiican yihiin; spaces-ku way seexdaan |

## Database-yo aan dhicin

| Qalab | Heer bilaash | Kaar ma u baahan yahay? | Qoraal |
|---|---|---|---|
| **Neon** | Postgres bilaash, wuu taagnaadaa | Maya | Jawaabta tooska ah ee dhibaatada Render Postgres |
| **Supabase** | Postgres bilaash + gelid + kaydin | Maya | Wuu hakadaa toddobaad dhaqdhaqaaq la'aan *buuxda* ka dib; isticmaalka ayuu ku toosaa |
| **Turso** | Database SQLite ku dhisan oo bilaash ah | Maya | Fudud oo degdeg ah barnaamijyada yaryar |
| **Cloudflare D1** | Heer bilaash | Maya | Wuxuu la lammaan yahay Pages/Workers |

## AI aad isticmaali karto intaad qorshe u kaydsanayso

- **Google AI Studio (heerka bilaashka ah ee Gemini API)** — xadad maalinle oo dhab ah oo la isticmaali karo. Wakiillada barashadooda iyo tijaabooyinka way ku filan yihiin. Koox waqti-buuxa ahse way u yar yihiin.
- **DeepSeek** — raqiis oo awood leh; sheekada bilaashka ahi waxay leedahay xadad waqtiyada mashquulka ku dhaca, API-guna waa lacag-sidaad-u-isticmaasho oo qiimo hoose leh. Helitaanku wuu kala duwan yahay.
- **Codex oo akoon ChatGPT oo bilaash ah leh** — wakiil dhab ah oo socodsiiya kooxaha `AGENTS.md` ee xirmadan, bilaash, xad fudud leh (eeg `FREE-PATH.so.md`). Isbeddelka ugu weyn ee dhisayaasha kaar-la'aanta ah.
- **Google Antigravity** — qalabka wakiilka bilaashka ah ee Google ee shakhsiyaadka akoon Google leh; wuxuu socodsiiyaa kooxaha `GEMINI.md` ee xirmadan.
- **Barnaamijyada bilaashka ah ee ChatGPT / Claude** — barashada iyo su'aalaha hal-mar ah way u fiican yihiin, habka taleefanka ee xirmadanna (`community-mode/`) si fiican ayay u socodsiiyaan. Barnaamijka sheekada Claude ee bilaashka ah faylasha kooxda ma socodsiin karo — Claude Code wuxuu u baahan yahay qorshe lacag leh.
- **Ollama (models maxalli ah)** — bilaash weligiis kumbuyuutarkaaga, kaar la'aan, internet la'aan soo-dejinta ka dib. Laptop dhexdhexaad ah models-ku way yaryar yihiin oo si muuqata ayay u daciifsan yihiin, taageerada Soomaaliguna maanta way liidataa. Qoraalka Ingiriisiga ee gaarka ah way u fiican yihiin; maskax kooxeed weli ma aha.
- **Lovable iyo dhisayaasha la midka ah** — heerka bilaashku waa dhadhamin: dhismooyin yar, kadibna lacag ayay weydiisaa. Halkaas ku tijaabi haddii aad jeceshahay; koobiga kaliya ee mashruucaagu ha ku noolaado lacag aadan bixin karin gadaasheeda.

## Dhibaatada kaarka — doorashooyin daacad ah

- Dhisayaasha qaarkood waxay isticmaalaan **qof qoyska ka mid ah oo dibadda jooga** si uu u hayo rukhsadda lacagta leh ee kaliya (qorshaha AI) inta wax kasta oo kale ay ku jiraan heerar bilaash ah oo kaar la'aan ah. Hal kaar, hal biil, soo-bandhigid yar.
- **Kaararka dollarka ee virtual-ka ah** suuqyo dhowr ah ayay ka jiraan; kharashyada iyo isku-halayntu aad ayay u kala duwan yihiin. Haddii aad mid tijaabiso, ku tijaabi tirada ugu yar marka hore oo hadhaag marnaba ha ku hayn.
- Marka qalab ku weydiiyo kaar "xaqiijin oo keliya" tijaabo bilaash ah, u qaado mid lacag leh: tijaabooyinku si aamusan ayay u beddelaan. Xusuusin jadwal dhig ka hor inta tijaabadu dhammaan — ama ka bood.

## Waxay tani uga dhigan tahay kooxdaada wakiillada

Kooxdaadu lafteedu waxay ku bilaabi kartaa **$0** — waddooyinka wakiillada bilaashka ah ee `FREE-PATH.so.md` (Codex oo akoon ChatGPT bilaash ah leh, Antigravity, fure API oo Gemini bilaash ah) waxay socodsiiyaan isla doorarka, xusuusta iyo wareegga barashada ee lacagta. Wax kasta oo ku xeeranna — repo-gan, faylashaada, martigelin static ah oo waxa Dhisahaagu sameeyo, database bilaash ah oo aan dhicin — waxay ku kici karaan $0. Qorshe AI oo lacag leh waa *kor-u-qaad meel* (xad sare, noocyo xoog badan), ma aha tigidh gelid. Bilaash ku bilow, xirmada bilaash ka dhig, oo marnaba ha u oggolaan heer dhacaya inuu hayo koobiga kaliya ee wax kasta.
