"""
German Führerschein (Driving License) Theory Test Questions Database.
Questions are in German (as per the official test), with explanations in 4 languages.
The first 10 questions are free; the rest require premium access.
"""

QUESTIONS = [
    {
        "id": 1,
        "category": "Vorfahrt",
        "question_de": "An einer Kreuzung ohne Verkehrszeichen gilt:",
        "options": [
            "A: Rechts vor links",
            "B: Links vor rechts",
            "C: Wer schneller ist, fährt zuerst",
            "D: Der von links Kommende hat Vorfahrt"
        ],
        "correct": "A",
        "explanation": {
            "badini": "Li Almanyayê, li xaçerêyên bê nîşanan, ya rastê pêşî ye.",
            "sorani": "لە ئەڵمانیا، لە چوارڕێیەکانی بێ نیشانە، ئەوەی لە ڕاستەوە دێت پێشتر دەچێت.",
            "arabic": "في ألمانيا، عند التقاطعات بدون إشارات، الأولوية للقادم من اليمين.",
            "english": "In Germany, at intersections without signs, right before left applies."
        }
    },
    {
        "id": 2,
        "category": "Verkehrszeichen",
        "question_de": "Was bedeutet ein rotes Dreieck mit der Spitze nach oben?",
        "options": [
            "A: Vorfahrt gewähren",
            "B: Gefahrzeichen – Achtung!",
            "C: Halteverbot",
            "D: Einbahnstraße"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Sêgoşeya sor a bi serê xwe yê jor nîşaneya metirsiyê ye.",
            "sorani": "سێگۆشەی سوور بە سەری بەرەو سەرەوە نیشانەی مەترسییە.",
            "arabic": "المثلث الأحمر برأسه للأعلى هو علامة تحذير من خطر.",
            "english": "A red triangle pointing up is a danger/warning sign."
        }
    },
    {
        "id": 3,
        "category": "Verhalten im Straßenverkehr",
        "question_de": "Wie verhalten Sie sich bei Gelblicht an der Ampel?",
        "options": [
            "A: Beschleunigen und schnell fahren",
            "B: Anhalten, wenn dies gefahrlos möglich ist",
            "C: Immer weiterfahren",
            "D: Sofort bremsen, auch bei Gefahr"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Di ronahiya zer de, heke hûn dikarin bê xeter rawestan, divê hûn rawestan.",
            "sorani": "لە ڕووناکی زەردا، ئەگەر دەتوانیت بەبێ مەترسی بوەستیت، دەبێت بوەستیت.",
            "arabic": "عند الضوء الأصفر، توقف إذا كان ذلك ممكناً بأمان.",
            "english": "At yellow light, stop if it is safely possible to do so."
        }
    },

    {
        "id": 4,
        "category": "Technik",
        "question_de": "Wann müssen Sie den Reifendruck prüfen?",
        "options": [
            "A: Nur bei der Hauptuntersuchung",
            "B: Regelmäßig und vor längeren Fahrten",
            "C: Nur im Winter",
            "D: Nur wenn der Reifen platt aussieht"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Divê hûn zexta lastîkan bi rêkûpêk û berî rêwîtiyên dirêj kontrol bikin.",
            "sorani": "دەبێت پەستانی تایەر بە بەردەوامی و پێش ڕێگای دوور بپشکنیت.",
            "arabic": "يجب فحص ضغط الإطارات بانتظام وقبل الرحلات الطويلة.",
            "english": "Check tire pressure regularly and before longer trips."
        }
    },
    {
        "id": 5,
        "category": "Erste Hilfe",
        "question_de": "Was ist die erste Maßnahme bei einem Verkehrsunfall?",
        "options": [
            "A: Unfallstelle absichern",
            "B: Sofort die Polizei rufen",
            "C: Fotos machen",
            "D: Den Unfallverursacher suchen"
        ],
        "correct": "A",
        "explanation": {
            "badini": "Gavara yekem ewlekirina cihê qezayê ye da ku bêtir qeza çênebe.",
            "sorani": "یەکەم هەنگاو ئەوەیە شوێنی ڕووداوەکە پارێزراو بکەیت بۆ ڕێگری لە مەترسیی زیاتر.",
            "arabic": "أول إجراء هو تأمين موقع الحادث لمنع المزيد من الخطر.",
            "english": "First action is to secure the accident scene to prevent further danger."
        }
    },
    {
        "id": 6,
        "category": "Vorfahrt",
        "question_de": "Sie nähern sich einer Kreuzung mit dem Verkehrszeichen 'Vorfahrt gewähren'. Was tun Sie?",
        "options": [
            "A: Weiterfahren ohne zu bremsen",
            "B: Den Querverkehr vorlassen",
            "C: Nur nach rechts schauen",
            "D: Hupen und weiterfahren"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Nîşana 'Vorfahrt gewähren' tê wê wateyê ku divê hûn li sekinînê bimînin û rê bidin.",
            "sorani": "نیشانەی 'Vorfahrt gewähren' واتا دەبێت ڕێگا بدەیت بە ئەوانەی لە ڕێگای تەوەرەوە دێن.",
            "arabic": "علامة 'أعطِ الأولوية' تعني يجب أن تترك حركة المرور المتقاطعة تمر أولاً.",
            "english": "The 'yield' sign means you must let cross traffic pass first."
        }
    },

    {
        "id": 7,
        "category": "Verkehrszeichen",
        "question_de": "Was bedeutet ein rundes blaues Schild mit weißem Pfeil nach rechts?",
        "options": [
            "A: Einbahnstraße nach rechts",
            "B: Vorgeschriebene Fahrtrichtung rechts",
            "C: Parkplatz rechts",
            "D: Rechts abbiegen verboten"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Nîşana şîn a gilover bi tîrê spî tê wateyê ku divê hûn wê aliyê biçin.",
            "sorani": "نیشانەی شینی بازنەیی بە تیری سپی واتا ڕێگای فەرمانکراوە بۆ ئەو لایە.",
            "arabic": "اللوحة الزرقاء الدائرية بسهم أبيض تعني الاتجاه المحدد للسير.",
            "english": "A round blue sign with a white arrow means prescribed driving direction."
        }
    },
    {
        "id": 8,
        "category": "Verhalten im Straßenverkehr",
        "question_de": "Innerorts gilt eine Höchstgeschwindigkeit von:",
        "options": [
            "A: 30 km/h",
            "B: 50 km/h",
            "C: 60 km/h",
            "D: 70 km/h"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Di nav bajar de leza herî zêde 50 km/h ye, heya ku nîşanek din hebe.",
            "sorani": "لە ناو شار بەرزترین خێرایی ٥٠ کم/کاتژ. مەگەر نیشانەیەکی تر هەبێت.",
            "arabic": "السرعة القصوى داخل المدن 50 كم/ساعة ما لم تشير لافتة أخرى.",
            "english": "The speed limit within city limits is 50 km/h unless otherwise posted."
        }
    },
    {
        "id": 9,
        "category": "Technik",
        "question_de": "Was müssen Sie tun, wenn die rote Öldruckkontrollleuchte während der Fahrt aufleuchtet?",
        "options": [
            "A: Weiterfahren bis zur nächsten Werkstatt",
            "B: Sofort anhalten und Motor abstellen",
            "C: Schneller fahren, damit der Motor sich kühlt",
            "D: Nur den Ölstand bei der nächsten Tankstelle prüfen"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Dema ku lampê rûnê sor ronî dike, divê hûn tavilê rawestan û motorê vemirînin.",
            "sorani": "کاتێک لامپەی سووری پەستانی ڕۆن دادەگیرسێت، دەبێت دەستبەجێ بوەستیت و مەکینەکە بکوژێنیتەوە.",
            "arabic": "عندما يضيء مصباح ضغط الزيت الأحمر، توقف فوراً وأطفئ المحرك.",
            "english": "When the red oil pressure light comes on, stop immediately and turn off the engine."
        }
    },
    {
        "id": 10,
        "category": "Erste Hilfe",
        "question_de": "Welche Telefonnummer hat der Notruf in Deutschland?",
        "options": [
            "A: 110",
            "B: 112",
            "C: 911",
            "D: 122"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Hejmara lezgîniyê li Almanyayê 112 ye (agirkuj û ambûlans).",
            "sorani": "ژمارەی فریاکەوتنی لەزگین لە ئەڵمانیا ١١٢ یە (ئاگرکوژێنەوە و ئامبولانس).",
            "arabic": "رقم الطوارئ في ألمانيا هو 112 (إطفاء وإسعاف).",
            "english": "The emergency number in Germany is 112 (fire and ambulance)."
        }
    },

    # --- PREMIUM QUESTIONS (11+) ---
    {
        "id": 11,
        "category": "Vorfahrt",
        "question_de": "Was bedeutet das Verkehrszeichen 'Stoppschild' (achteckig, rot)?",
        "options": [
            "A: Langsam fahren",
            "B: Anhalten und Vorfahrt gewähren",
            "C: Nur bei Gegenverkehr anhalten",
            "D: Vorfahrt beachten"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Nîşana Stop tê wê wateyê ku divê hûn bi temamî rawestan û rê bidin.",
            "sorani": "نیشانەی وەستان واتا دەبێت بە تەواوی بوەستیت و ڕێگا بدەیت.",
            "arabic": "علامة التوقف تعني يجب التوقف تماماً وإعطاء الأولوية.",
            "english": "The stop sign means you must come to a complete stop and yield."
        }
    },
    {
        "id": 12,
        "category": "Verhalten im Straßenverkehr",
        "question_de": "Wie weit muss der Abstand zum vorausfahrenden Fahrzeug auf der Autobahn mindestens sein?",
        "options": [
            "A: 10 Meter",
            "B: Halber Tachowert in Metern",
            "C: 2 Autolängen",
            "D: 100 Meter"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Li otobanan, dûrahiya ewle nîvê hejmara lezê bi metreyan e (mînak: 100 km/h = 50 m).",
            "sorani": "لە ئۆتۆبان، دووری سەلامەت نیوەی ژمارەی خێرایی بە مەتر (بۆ نموونە: ١٠٠ کم/کاتژ = ٥٠ م).",
            "arabic": "على الطريق السريع، المسافة الآمنة هي نصف رقم السرعة بالأمتار.",
            "english": "On the highway, safe distance is half the speedometer reading in meters."
        }
    },
    {
        "id": 13,
        "category": "Verkehrszeichen",
        "question_de": "Was bedeutet ein rundes Schild mit rotem Rand und der Zahl 30?",
        "options": [
            "A: Mindestgeschwindigkeit 30 km/h",
            "B: Höchstgeschwindigkeit 30 km/h",
            "C: Empfohlene Geschwindigkeit 30 km/h",
            "D: Entfernung 30 km"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Nîşana gilover bi keviya sor û hejmarê leza herî zêde nîşan dide.",
            "sorani": "نیشانەی بازنەیی بە لێواری سوور و ژمارە بەرزترین خێرایی دەردەخات.",
            "arabic": "اللوحة الدائرية بحافة حمراء ورقم تشير إلى الحد الأقصى للسرعة.",
            "english": "A round sign with red border and number indicates maximum speed limit."
        }
    },
    {
        "id": 14,
        "category": "Technik",
        "question_de": "Wann sollten Sie Winterreifen verwenden?",
        "options": [
            "A: Nur bei Schnee",
            "B: Bei Glatteis, Schneeglätte, Schneematsch, Eis- oder Reifglätte",
            "C: Von Dezember bis Februar",
            "D: Nur auf der Autobahn im Winter"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Lastîkên zivistanê hewce ne dema ku şert û mercên rêgeh sar in (qeşa, şil, cemedê).",
            "sorani": "تایەری زستانە پێویستە کاتێک باری ڕێگا سارد بن (بەفر، شل، سەهۆڵ).",
            "arabic": "إطارات الشتاء مطلوبة عند ظروف الطريق الباردة (ثلج، جليد، صقيع).",
            "english": "Winter tires are required in wintry road conditions (ice, snow, slush, frost)."
        }
    },
    {
        "id": 15,
        "category": "Erste Hilfe",
        "question_de": "In welcher Reihenfolge gehen Sie bei einem Unfall vor?",
        "options": [
            "A: Absichern – Notruf – Erste Hilfe",
            "B: Notruf – Absichern – Erste Hilfe",
            "C: Erste Hilfe – Notruf – Absichern",
            "D: Fotos – Notruf – Warten"
        ],
        "correct": "A",
        "explanation": {
            "badini": "Rêza rast: Ewlekirin – Gazîkirina lezgîniyê – Alîkariya yekem.",
            "sorani": "ڕیزبەندی دروست: ئەوەی شوێنەکە پارێزراو بکەیت – پەیوەندی فریاکەوتن – یارمەتی یەکەم.",
            "arabic": "الترتيب الصحيح: تأمين الموقع – الاتصال بالطوارئ – الإسعافات الأولية.",
            "english": "Correct order: Secure scene – Emergency call – First aid."
        }
    },

    {
        "id": 16,
        "category": "Vorfahrt",
        "question_de": "Wer hat Vorfahrt, wenn die Ampel ausgefallen ist?",
        "options": [
            "A: Der von links Kommende",
            "B: Es gilt rechts vor links",
            "C: Der Schnellere",
            "D: Niemand, alle müssen warten"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Dema ku çirax naxebite, qaîdeya 'rastê pêşî' dikeve kar.",
            "sorani": "کاتێک ترافیک لایت کار ناکات، یاسای 'ڕاست پێشتر' جێبەجێ دەبێت.",
            "arabic": "عند تعطل إشارة المرور، تطبق قاعدة أولوية اليمين.",
            "english": "When traffic lights are out of order, right-before-left rule applies."
        }
    },
    {
        "id": 17,
        "category": "Verhalten im Straßenverkehr",
        "question_de": "Dürfen Sie auf der Autobahn rechts überholen?",
        "options": [
            "A: Ja, immer",
            "B: Nein, niemals",
            "C: Nur bei Stau oder stockendem Verkehr (bis 60 km/h)",
            "D: Nur nachts"
        ],
        "correct": "C",
        "explanation": {
            "badini": "Li otobanan, hûn tenê dikarin ji rastê derbas bibin dema ku trafîk hêdî ye (heya 60 km/h).",
            "sorani": "لە ئۆتۆبان، تەنها دەتوانیت لە ڕاستەوە تێپەڕیت کاتێک هاتووچۆ هێواش بێت (تا ٦٠ کم/کاتژ).",
            "arabic": "على الطريق السريع، يُسمح بالتجاوز من اليمين فقط عند الازدحام (حتى 60 كم/ساعة).",
            "english": "On the Autobahn, passing on the right is only allowed in slow/congested traffic (up to 60 km/h)."
        }
    },
    {
        "id": 18,
        "category": "Verkehrszeichen",
        "question_de": "Was zeigt ein weißes Schild mit schwarzem Ortsnamen an?",
        "options": [
            "A: Beginn einer geschlossenen Ortschaft (50 km/h)",
            "B: Touristeninformation",
            "C: Nur ein Hinweis ohne Geschwindigkeitsbegrenzung",
            "D: Ende der Ortschaft"
        ],
        "correct": "A",
        "explanation": {
            "badini": "Nîşana navê gund/bajêr li ser zemin spî destpêka devera niştecih e (50 km/h).",
            "sorani": "نیشانەی ناوی شوێن لەسەر بنەمای سپی دەستپێکی ناوچەی نیشتەجێبوونە (٥٠ کم/کاتژ).",
            "arabic": "لوحة اسم المكان على خلفية بيضاء تعني بداية منطقة سكنية (50 كم/ساعة).",
            "english": "A place name sign on white background means start of a built-up area (50 km/h limit)."
        }
    },
    {
        "id": 19,
        "category": "Technik",
        "question_de": "Was bewirkt das ABS (Antiblockiersystem)?",
        "options": [
            "A: Es verkürzt den Bremsweg",
            "B: Es verhindert das Blockieren der Räder beim Bremsen",
            "C: Es bremst automatisch vor Hindernissen",
            "D: Es verhindert Aquaplaning"
        ],
        "correct": "B",
        "explanation": {
            "badini": "ABS rê nade ku çerx di dema frengirê de bisekinin, da hûn kontrol biparêzin.",
            "sorani": "ABS ڕێگا لە قفڵبوونی تایەر دەگرێت کاتی بریک، بۆ ئەوەی کۆنترۆڵت بمێنێتەوە.",
            "arabic": "نظام ABS يمنع انغلاق العجلات عند الفرملة للحفاظ على التحكم بالتوجيه.",
            "english": "ABS prevents wheel lock-up during braking so you maintain steering control."
        }
    },
    {
        "id": 20,
        "category": "Erste Hilfe",
        "question_de": "Wie lautet die stabile Seitenlage?",
        "options": [
            "A: Person auf den Rücken legen",
            "B: Person auf die Seite legen, Kopf überstrecken, Mund öffnen",
            "C: Person sitzend lagern",
            "D: Person auf den Bauch legen"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Pozîsyona alî ya aram: kes li alî xwe raze, serê wî/wê vekişîne, devê wî/wê veke.",
            "sorani": "شێوازی لاوەخوابوون: کەسەکە لەسەر لای خۆی بخەوێنە، سەری ڕاکێشە، دەمی بکەرەوە.",
            "arabic": "وضع الإفاقة الجانبي: ضع الشخص على جانبه، أمِل رأسه للخلف، افتح فمه.",
            "english": "Recovery position: lay person on their side, tilt head back, open mouth."
        }
    },

    {
        "id": 21,
        "category": "Verhalten im Straßenverkehr",
        "question_de": "Welchen Mindestabstand müssen Sie beim Überholen eines Radfahrers innerorts einhalten?",
        "options": [
            "A: 0,5 Meter",
            "B: 1,5 Meter",
            "C: 2,0 Meter",
            "D: 1,0 Meter"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Di nav bajêr de, divê herî kêm 1.5 metre ji bisîkletçiyan dûr bimînin.",
            "sorani": "لە ناو شار، دەبێت لانیکەم ١.٥ مەتر لە پاسکیلسواران دوور بیت.",
            "arabic": "داخل المدن، يجب ترك مسافة لا تقل عن 1.5 متر عند تجاوز الدراجات.",
            "english": "Within city limits, maintain at least 1.5 meters distance when passing cyclists."
        }
    },
    {
        "id": 22,
        "category": "Vorfahrt",
        "question_de": "Welches Zeichen zeigt eine Vorfahrtstraße an?",
        "options": [
            "A: Rotes Dreieck",
            "B: Gelbe Raute auf weißem Grund",
            "C: Blaues rundes Schild",
            "D: Rotes Achteck"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Nîşana rêya pêşîn rombek zer e li ser zemin spî.",
            "sorani": "نیشانەی ڕێگای سەرەکی لۆزیەکی زەردە لەسەر بنەمای سپی.",
            "arabic": "علامة طريق الأولوية هي معين أصفر على خلفية بيضاء.",
            "english": "The priority road sign is a yellow diamond on white background."
        }
    },
    {
        "id": 23,
        "category": "Technik",
        "question_de": "Was müssen Sie bei der Beladung Ihres Fahrzeugs beachten?",
        "options": [
            "A: Nur das Gewicht ist wichtig",
            "B: Zulässiges Gesamtgewicht und sichere Ladungssicherung",
            "C: Die Farbe der Ladung",
            "D: Nur die Höhe der Ladung"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Divê hûn giraniya destûrî û ewlehiya barkêşkirinê bihesibînin.",
            "sorani": "دەبێت کێشی ڕێگەپێدراو و پاراستنی بارەکە بگریتە بەر.",
            "arabic": "يجب مراعاة الوزن الإجمالي المسموح وتأمين الحمولة بشكل آمن.",
            "english": "You must observe the permissible total weight and secure the load safely."
        }
    },
    {
        "id": 24,
        "category": "Verhalten im Straßenverkehr",
        "question_de": "Was müssen Sie beim Einfahren in den Kreisverkehr beachten?",
        "options": [
            "A: Sie haben immer Vorfahrt",
            "B: Fahrzeuge im Kreisverkehr haben Vorfahrt",
            "C: Der von rechts Kommende hat Vorfahrt",
            "D: Blinken beim Einfahren"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Di dorvegerê de, ew ên ku berê di hundur de ne pêşî hene.",
            "sorani": "لە خولگەدا، ئەو ئۆتۆمبیلانەی لە ناوەوەن پێشترن.",
            "arabic": "في الدوار، المركبات الموجودة داخل الدوار لها الأولوية.",
            "english": "In a roundabout, vehicles already inside have priority."
        }
    },
    {
        "id": 25,
        "category": "Verkehrszeichen",
        "question_de": "Was bedeutet ein Schild mit durchgestrichenem Ortsnamen?",
        "options": [
            "A: Ortschaft gesperrt",
            "B: Ende der geschlossenen Ortschaft",
            "C: Umleitung",
            "D: Baustelle voraus"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Navê gundê bi xêzeke sor hatiye jêbirin tê wateyê ku devera niştecih qediya.",
            "sorani": "ناوی شوێنەکە بە هێڵی سووری بەسەریدا واتا کۆتایی ناوچەی نیشتەجێبوون.",
            "arabic": "اسم المكان مشطوب بخط أحمر يعني نهاية المنطقة السكنية.",
            "english": "Place name crossed out with red line means end of built-up area."
        }
    },

    {
        "id": 26,
        "category": "Erste Hilfe",
        "question_de": "Was gehört in einen Verbandskasten?",
        "options": [
            "A: Nur Pflaster",
            "B: Verbandmaterial, Schere, Handschuhe, Rettungsdecke",
            "C: Medikamente und Tabletten",
            "D: Nur eine Warnweste"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Sindoqa alîkariya yekem divê tê de: bandejan, meqes, destik, û betaniya rizgarkirinê hebin.",
            "sorani": "سندووقی یارمەتی یەکەم دەبێت تێیدا: باندێژ، مەقەس، دەستاوان، و بەتانیەی ڕزگارکردن.",
            "arabic": "حقيبة الإسعاف يجب أن تحتوي: ضمادات، مقص، قفازات، وبطانية إنقاذ.",
            "english": "First aid kit must contain: bandages, scissors, gloves, and rescue blanket."
        }
    },
    {
        "id": 27,
        "category": "Vorfahrt",
        "question_de": "Ein Polizist regelt den Verkehr. Er steht mit ausgestreckten Armen zur Seite. Was bedeutet das für Sie, wenn Sie von vorne kommen?",
        "options": [
            "A: Freie Fahrt",
            "B: Halt – Sie müssen warten",
            "C: Langsam fahren",
            "D: Rechts abbiegen"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Dema polîs destên xwe ber bi we ve dirêj dike, divê hûn rawestan.",
            "sorani": "کاتێک پۆلیس دەستەکانی بەرەو تۆ درێژ دەکات، دەبێت بوەستیت.",
            "arabic": "عندما يمد الشرطي ذراعيه نحوك، يجب أن تتوقف.",
            "english": "When a police officer extends arms towards you, you must stop."
        }
    },
    {
        "id": 28,
        "category": "Verhalten im Straßenverkehr",
        "question_de": "Ab welchem Blutalkoholwert gilt absolutes Fahrverbot für Fahranfänger?",
        "options": [
            "A: 0,3 Promille",
            "B: 0,0 Promille",
            "C: 0,5 Promille",
            "D: 1,1 Promille"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Ji bo ajokarên nû (di 2 salên pêşîn de), sînorê alkholê 0.0 promîl e.",
            "sorani": "بۆ شۆفێرانی نوێ (لە ٢ ساڵی یەکەم)، ئاستی ئەلکوحۆل ٠.٠ پرۆمیل دەبێت.",
            "arabic": "للسائقين الجدد (خلال أول سنتين)، حد الكحول هو 0.0 بالمل.",
            "english": "For new drivers (during first 2 years), the alcohol limit is 0.0 per mille."
        }
    },
    {
        "id": 29,
        "category": "Technik",
        "question_de": "Was ist die Aufgabe der Lichtmaschine?",
        "options": [
            "A: Sie startet den Motor",
            "B: Sie erzeugt Strom und lädt die Batterie",
            "C: Sie kühlt den Motor",
            "D: Sie regelt die Geschwindigkeit"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Generatora ronahiyê (alternator) kareba çêdike û pîlê tije dike dema motor dixebite.",
            "sorani": "جێنەرەیتەری ڕووناکی (ئالتێرنەیتەر) کارەبا دروست دەکات و باتری پڕ دەکاتەوە کاتی کارکردنی مەکینە.",
            "arabic": "مولد الكهرباء (الدينامو) ينتج تياراً كهربائياً ويشحن البطارية أثناء تشغيل المحرك.",
            "english": "The alternator generates electricity and charges the battery while the engine runs."
        }
    },
    {
        "id": 30,
        "category": "Verkehrszeichen",
        "question_de": "Was bedeutet ein blaues rechteckiges Schild mit weißem 'P'?",
        "options": [
            "A: Polizeistation",
            "B: Parkplatz",
            "C: Privatstraße",
            "D: Postamt"
        ],
        "correct": "B",
        "explanation": {
            "badini": "Nîşana şîn a çargoşe bi 'P' ya spî cihê parkkirinê nîşan dide.",
            "sorani": "نیشانەی شینی چوارگۆشە بە 'P' ی سپی شوێنی پارکردن نیشان دەدات.",
            "arabic": "اللوحة الزرقاء المستطيلة بحرف 'P' أبيض تشير إلى موقف سيارات.",
            "english": "A blue rectangular sign with white 'P' indicates a parking area."
        }
    },
]

# Constants
FREE_QUESTION_LIMIT = 10
