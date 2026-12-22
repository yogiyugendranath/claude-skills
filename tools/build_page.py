"""Build the download page (docs/), the skills table in README.md and marketplace.json from one list.

Run:  python tools/build_page.py
Edit the words here, not in docs/index.html.
"""
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/yogiyugendranath/claude-skills"
SITE = "https://yogiyugendranath.github.io/claude-skills/"


def t(en, ne, hi):
    return f'<span lang="en">{en}</span><span lang="ne">{ne}</span><span lang="hi">{hi}</span>'


# group id, flag colour, flag text colour, flag word, skills: (id, title, what it does, example)
# Each wording is (English, Nepali, Hindi).
GROUPS = [
    ("healing", "#2A6496", "#fff", ("Healing", "उपचार", "हीलिंग"), [
        ("healer-session-guide",
         ("Look after a client well", "Client को राम्रो हेरचाह", "क्लाइंट की अच्छी देखभाल"),
         ("Questions to ask, consent, safety check, notes and aftercare.", "के सोध्ने, सहमति, सुरक्षा जाँच, टिपोट र पछिको हेरचाह।", "क्या पूछें, सहमति, सुरक्षा जाँच, नोट्स और बाद की देखभाल।"),
         ("A new client who cannot sleep is coming tomorrow. What should I ask?", "भोलि निद्रा नलाग्ने नयाँ client आउँदै हुनुहुन्छ। के के सोध्ने?", "कल एक नया client आ रहा है जिसे नींद नहीं आती। क्या क्या पूछूँ?")),
        ("healer-message-writer",
         ("Write messages people trust", "भरोसा लाग्ने सन्देश लेख्ने", "भरोसे वाले मैसेज लिखें"),
         ("WhatsApp replies, posts and class notices, without false cure claims.", "WhatsApp को जवाफ, पोस्ट र कक्षाको सूचना, निको पार्ने झूटा दाबी बिना।", "WhatsApp के जवाब, पोस्ट और क्लास की सूचना, इलाज के झूठे दावे के बिना।"),
         ("Write a WhatsApp notice for my free Sunday meditation class.", "आइतबारको निःशुल्क ध्यान कक्षाको WhatsApp सूचना लेखिदिनुहोस्।", "रविवार की मुफ़्त ध्यान क्लास के लिए WhatsApp सूचना लिख दीजिए।")),
        ("healer-practice-organizer",
         ("Keep work and money in order", "काम र पैसाको हिसाब", "काम और पैसों का हिसाब"),
         ("Bookings, income, expenses, fees and a weekly plan.", "Booking, आम्दानी, खर्च, शुल्क र हप्ताको योजना।", "बुकिंग, कमाई, खर्च, फ़ीस और हफ़्ते की योजना।"),
         ("Make this week's accounts: Sita paid 1500, Ram owes 2000, rent 4000.", "यो हप्ताको हिसाब बनाइदिनुहोस्: सीताले 1500 दिइन्, रामको 2000 बाँकी, भाडा 4000।", "इस हफ़्ते का हिसाब बना दीजिए: सीता ने 1500 दिए, राम के 2000 बाकी, किराया 4000।")),
        ("energy-healing-guide",
         ("Reiki, Lama Fera and energy healing", "रेकी, लामा फेरा र ऊर्जा उपचार", "रेकी, लामा फेरा और ऊर्जा हीलिंग"),
         ("Self-practice plans, session flow, class notes and honest words for clients.", "आफ्नै अभ्यासको योजना, सत्रको क्रम, कक्षाको नोट र client लाई भन्ने इमानदार कुरा।", "अपने अभ्यास की योजना, सेशन का क्रम, क्लास नोट्स और क्लाइंट के लिए सच्ची बात।"),
         ("Make me a 21-day Reiki self-practice plan, 15 minutes a day.", "दिनको 15 मिनेटको 21 दिने रेकी अभ्यास योजना बनाइदिनुहोस्।", "रोज़ 15 मिनट की 21 दिन की रेकी अभ्यास योजना बना दीजिए।")),
    ]),
    ("life", "#F8F1E4", "#351018", ("Daily life", "दैनिक जीवन", "रोज़ का जीवन"), [
        ("everyday-problem-guide",
         ("Find the next step in a problem", "समस्यामा अर्को कदम भेट्टाउने", "समस्या में अगला कदम"),
         ("Family, money, marriage, exams, work and grief, one calm step at a time.", "परिवार, पैसा, विवाह, परीक्षा, काम र शोक, शान्त भएर एक एक कदम।", "परिवार, पैसा, शादी, परीक्षा, काम और शोक, शांति से एक एक कदम।"),
         ("My father wants me to marry now, but I want to study. How do I talk to him?", "बुबा अहिले नै बिहे गर भन्नुहुन्छ, म पढ्न चाहन्छु। कसरी कुरा गर्ने?", "पिताजी अभी शादी करने को कह रहे हैं, मैं पढ़ना चाहती हूँ। उनसे कैसे बात करूँ?")),
        ("jadu-tona-help",
         ("Fear of jadu tona, nazar or black magic", "जादु टुना, नजर वा टुनामुनाको डर", "जादू टोना, नज़र या काले जादू का डर"),
         ("Calm help, a next step, and how to spot a cheating baba.", "शान्त सहयोग, अर्को कदम, र ठग्ने बाबा चिन्ने तरिका।", "शांत मदद, अगला कदम, और ठग बाबा को पहचानने का तरीक़ा।"),
         ("A baba wants 80,000 to remove black magic. What should I do?", "बाबाले टुना हटाउन 80,000 माग्नुभयो। के गरूँ?", "बाबा काला जादू हटाने के 80,000 माँग रहे हैं। क्या करूँ?")),
        ("small-shop-helper",
         ("Run a small shop or home business", "सानो पसल वा घरेलु व्यवसाय", "छोटी दुकान या घर का काम"),
         ("Prices, udhaar, reminders, stock, offers and daily accounts.", "मूल्य, उधारो, सम्झाउने सन्देश, सामान, अफर र दैनिक हिसाब।", "दाम, उधार, याद दिलाने के मैसेज, स्टॉक, ऑफ़र और रोज़ का हिसाब।"),
         ("Cloth costs 600 and a kurta takes me 3 hours. What price should I ask?", "कपडा 600 पर्छ र कुर्ता सिउन 3 घण्टा लाग्छ। कति मूल्य राखूँ?", "कपड़ा 600 का है और कुर्ता सिलने में 3 घंटे लगते हैं। क्या दाम रखूँ?")),
    ]),
    ("devi", "#C2362F", "#fff", ("Devi, mantra", "देवी, मन्त्र", "देवी, मंत्र"), [
        ("devi-tantra-guide",
         ("Kali, Das Mahavidya, Navadurga and tantra", "काली, दश महाविद्या, नवदुर्गा र तन्त्र", "काली, दस महाविद्या, नवदुर्गा और तंत्र"),
         ("Stories, meaning and simple home worship, without fear.", "कथा, अर्थ र घरमै गर्ने सरल पूजा, डर बिना।", "कथा, अर्थ और घर की सरल पूजा, बिना डर के।"),
         ("Make a simple nine-day Navratri plan for a working person.", "जागिर गर्ने मान्छेका लागि नवरात्रको नौ दिने सरल योजना बनाइदिनुहोस्।", "नौकरी करने वाले के लिए नवरात्रि की नौ दिन की सरल योजना बना दीजिए।")),
        ("kali-sadhana-guide",
         ("Maa Kali: forms, mantra, stotra and sadhana", "माँ काली: रूप, मन्त्र, स्तोत्र र साधना", "माँ काली: रूप, मंत्र, स्तोत्र और साधना"),
         ("Her forms, open mantras with meaning, Kali Puja at home and which texts to trust.", "उहाँका रूप, अर्थसहित खुला मन्त्र, घरमा काली पूजा र भरोसा गर्न सकिने ग्रन्थ।", "उनके रूप, अर्थ सहित खुले मंत्र, घर पर काली पूजा और भरोसेमंद ग्रंथ।"),
         ("I want to start Kali sadhana at home. Where do I begin?", "म घरमै काली साधना सुरु गर्न चाहन्छु। कहाँबाट सुरु गरूँ?", "मैं घर पर काली साधना शुरू करना चाहता हूँ। कहाँ से शुरू करूँ?")),
        ("mantra-yantra-guide",
         ("Mantra, yantra and japa", "मन्त्र, यन्त्र र जप", "मंत्र, यंत्र और जप"),
         ("What a mantra means, how to say it, and how to sit with a yantra.", "मन्त्रको अर्थ, उच्चारण, र यन्त्रसँग बसेर ध्यान गर्ने तरिका।", "मंत्र का अर्थ, उच्चारण, और यंत्र के साथ ध्यान का तरीक़ा।"),
         ("What does the Gayatri Mantra mean, and how do I start japa?", "गायत्री मन्त्रको अर्थ के हो, र जप कसरी सुरु गर्ने?", "गायत्री मंत्र का अर्थ क्या है, और जप कैसे शुरू करूँ?")),
        ("gita-life-guide",
         ("Bhagavad Gita for real life", "जीवनका लागि भगवद्गीता", "जीवन के लिए भगवद्गीता"),
         ("One verse, its plain meaning, and one step for today.", "एउटा श्लोक, त्यसको सरल अर्थ, र आजको एउटा कदम।", "एक श्लोक, उसका सरल अर्थ, और आज का एक क़दम।"),
         ("I am afraid of my exam result. What does the Gita say?", "मलाई परीक्षाको नतिजाको डर छ। गीताले के भन्छ?", "मुझे परीक्षा के नतीजे का डर है। गीता क्या कहती है?")),
        ("daily-sadhana-planner",
         ("Build a small daily practice", "सानो दैनिक साधना", "छोटी सी रोज़ की साधना"),
         ("A routine that fits your time, family and health.", "तपाईंको समय, परिवार र स्वास्थ्यसँग मिल्ने दिनचर्या।", "आपके समय, परिवार और सेहत के हिसाब से दिनचर्या।"),
         ("I have 10 minutes in the morning. Make me a 21-day plan.", "बिहान मसँग 10 मिनेट छ। 21 दिनको योजना बनाइदिनुहोस्।", "सुबह मेरे पास 10 मिनट हैं। 21 दिन की योजना बना दीजिए।")),
    ]),
    ("tirtha", "#2F7048", "#fff", ("Tirtha", "तीर्थ", "तीर्थ"), [
        ("nepal-shakti-peeth-guide",
         ("Shakti Peeths and Devi temples of Nepal", "नेपालका शक्तिपीठ र देवी मन्दिर", "नेपाल के शक्तिपीठ और देवी मंदिर"),
         ("Guhyeshwari, Muktinath, Pathibhara, Manakamana, Dakshinkali and more.", "गुह्येश्वरी, मुक्तिनाथ, पाथीभरा, मनकामना, दक्षिणकाली र अरू।", "गुह्येश्वरी, मुक्तिनाथ, पाथीभरा, मनकामना, दक्षिणकाली और अन्य।"),
         ("Which Shakti Peeths are in Nepal, and which can I visit in two days?", "नेपालमा कुन कुन शक्तिपीठ छन्, दुई दिनमा कहाँ जान सकिन्छ?", "नेपाल में कौन से शक्तिपीठ हैं, और दो दिन में कहाँ जा सकते हैं?")),
        ("tirtha-yatra-planner",
         ("12 Jyotirlinga and Shakti Peeth yatra", "12 ज्योतिर्लिङ्ग र शक्तिपीठ यात्रा", "12 ज्योतिर्लिंग और शक्तिपीठ यात्रा"),
         ("Honest lists, day plan, budget and care for elders.", "भरपर्दो सूची, दिनको योजना, बजेट र बूढापाकाको ख्याल।", "सही सूची, दिन की योजना, बजट और बुज़ुर्गों का ध्यान।"),
         ("Plan Ujjain and Omkareshwar in 3 days with my 70-year-old mother.", "70 वर्षकी आमासँग 3 दिनमा उज्जैन र ओंकारेश्वर जाने योजना बनाइदिनुहोस्।", "70 साल की माँ के साथ 3 दिन में उज्जैन और ओंकारेश्वर की योजना बना दीजिए।")),
    ]),
    ("jyotish", "#E0AE35", "#351018", ("Jyotish, mind", "ज्योतिष, मन", "ज्योतिष, मन"), [
        ("kundli-jyotish-guide",
         ("Understand a kundli without fear", "कुण्डली र चिना, डर बिना बुझ्ने", "कुंडली को बिना डर के समझें"),
         ("Rashi, dasha, Mangal dosha, Sade Sati and gun milan in simple words.", "राशि, दशा, मङ्गल दोष, साढेसाती र गुण मिलान सरल भाषामा।", "राशि, दशा, मंगल दोष, साढ़े साती और गुण मिलान सरल शब्दों में।"),
         ("They say I am manglik. What does it mean, and should I worry?", "मलाई माङ्गलिक भन्छन्। यसको अर्थ के हो, डराउनुपर्छ?", "लोग मुझे मांगलिक कहते हैं। इसका मतलब क्या है, क्या डरना चाहिए?")),
        ("numerology-ank-jyotish",
         ("Numerology (Ank Jyotish)", "अङ्क ज्योतिष", "अंक ज्योतिष"),
         ("Mulank, bhagyank and name number, worked out step by step.", "मूलाङ्क, भाग्याङ्क र नामाङ्क, हिसाब देखाएर।", "मूलांक, भाग्यांक और नामांक, हिसाब दिखाकर।"),
         ("My birth date is 27 August 1990. What are my mulank and bhagyank?", "मेरो जन्ममिति 27 अगस्ट 1990 (AD) हो। मेरो मूलाङ्क र भाग्याङ्क कति हो?", "मेरी जन्मतिथि 27 अगस्त 1990 है। मेरा मूलांक और भाग्यांक क्या है?")),
        ("hypnosis-plr-guide",
         ("Self-hypnosis and past life regression", "आत्म-सम्मोहन र पूर्वजन्म प्रतिगमन", "आत्म-सम्मोहन और पूर्वजन्म प्रतिगमन"),
         ("Safe relaxation scripts, consent, neutral questions and aftercare.", "सुरक्षित विश्रामको script, सहमति, निष्पक्ष प्रश्न र पछिको हेरचाह।", "सुरक्षित रिलैक्सेशन script, सहमति, निष्पक्ष सवाल और बाद की देखभाल।"),
         ("Write a 10-minute sleep relaxation script in English.", "निद्राका लागि 10 मिनेटको विश्राम script नेपालीमा लेखिदिनुहोस्।", "नींद के लिए 10 मिनट की रिलैक्सेशन script हिन्दी में लिख दीजिए।")),
        ("astral-travel-journal",
         ("Astral travel, dreams and sleep paralysis", "सूक्ष्म यात्रा, सपना र निद्रामा चल्न नसक्नु", "सूक्ष्म यात्रा, सपने और नींद में हिल न पाना"),
         ("A journal, a gentle practice, and calm answers to common fears.", "डायरी, हल्का अभ्यास, र डरका शान्त उत्तर।", "डायरी, हल्का अभ्यास, और आम डर के शांत जवाब।"),
         ("At night I wake and cannot move. Is this astral travel?", "राति ब्युँझिन्छु तर चल्न सक्दिनँ। के यो सूक्ष्म यात्रा हो?", "रात को जागता हूँ पर हिल नहीं पाता। क्या यह सूक्ष्म यात्रा है?")),
    ]),
]
SKILLS = [s for g in GROUPS for s in g[4]]

STEPS = [
    (("Download a skill", "Skill डाउनलोड गर्नुहोस्", "Skill डाउनलोड कीजिए"),
     ("Keep the ZIP file as it is. Do not unzip it.", "ZIP फाइल जस्ताको तस्तै राख्नुहोस्। Unzip नगर्नुहोस्।",
      "ZIP फ़ाइल को वैसे ही रखिए। Unzip मत कीजिए।")),
    (("Add it to Claude", "Claude मा थप्नुहोस्", "Claude में जोड़िए"),
     ('Open <a href="https://claude.ai/customize/skills/yours">your skills page</a>, choose Add, then Upload skill. A free account is enough.',
      '<a href="https://claude.ai/customize/skills/yours">Claude को skills पेज</a> खोल्नुहोस्, Add अनि Upload skill थिच्नुहोस्। निःशुल्क खाता भए पुग्छ।',
      '<a href="https://claude.ai/customize/skills/yours">Claude का skills पेज</a> खोलिए, Add और फिर Upload skill दबाइए। मुफ़्त अकाउंट काफ़ी है।')),
    (("Write as you speak", "बोलेजस्तै लेख्नुहोस्", "जैसे बोलते हैं, वैसे लिखिए"),
     ("Start a new chat and try the example under the skill.", "नयाँ chat खोलेर skill मुनिको उदाहरण लेखेर हेर्नुहोस्।",
      "नई chat खोलकर skill के नीचे वाला उदाहरण लिखकर देखिए।")),
]

flags = "".join(
    f'<li style="--c:{c};--ink:{ink}"><a href="#{g}">{t(*word)}</a></li>'
    for g, c, ink, word, _ in GROUPS)


def row(c, i, title, what, ex):
    return f'''
<article id="{i}" style="--c:{c}">
<div><h3>{t(*title)}</h3><p>{t(*what)}</p>
<p class="try"><b>{t("Try writing:", "यसरी लेख्नुहोस्:", "ऐसे लिखिए:")}</b> {t(*(f"“{x}”" for x in ex))}</p></div>
<a class="btn" href="{REPO}/raw/main/downloads/{i}.zip" aria-label="Download {i}">{t("Download", "डाउनलोड", "डाउनलोड")}</a>
</article>'''


rows = "".join(
    f'<section aria-labelledby="{g}"><h2 id="{g}">{t(*word)}</h2>{"".join(row(c, *s) for s in skills)}</section>'
    for g, c, ink, word, skills in GROUPS)
listing = json.dumps({
    "@context": "https://schema.org", "@type": "ItemList",
    "name": "Free Claude skills for healers, seekers and families in India and Nepal",
    "itemListElement": [{"@type": "ListItem", "position": n, "item": {
        "@type": "SoftwareApplication", "name": title[0], "alternateName": [i, title[1], title[2]],
        "description": what[0], "url": f"{SITE}#{i}", "downloadUrl": f"{REPO}/raw/main/downloads/{i}.zip",
        "applicationCategory": "LifestyleApplication", "operatingSystem": "Any", "inLanguage": ["en", "ne", "hi"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": {"@type": "Person", "name": "Yogi Yugendranath", "url": "https://drsubedi.academy"},
    }} for n, (i, title, what, ex) in enumerate(SKILLS, 1)]}, ensure_ascii=False)
steps = "".join(f"<li><h3>{t(*a)}</h3><p>{t(*b)}</p></li>" for a, b in STEPS)
tel = lambda n: f'<a href="tel:{n}">{n}</a>'

html = f'''<!DOCTYPE html>
<html lang="en" data-l="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Free Claude skills: Shakti Peeth, tantra, mantra, jyotish, healing | Yogi Yugendranath</title>
<meta name="description" content="{len(SKILLS)} free Claude skills for India and Nepal: Shakti Peeth, Kali and Das Mahavidya, mantra, kundli, numerology, Reiki, jadu tona fear, daily life. In Nepali, Hindi and English.">
<meta property="og:title" content="Free Claude skills by Yogi Yugendranath: Devi, mantra, jyotish, healing and daily life">
<meta property="og:description" content="{len(SKILLS)} free downloads for India and Nepal, in Nepali, Hindi and English.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}banner.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#351018">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 5 5'%3E%3Cpath fill='%23C2362F' d='M0 0h5v5H0z'/%3E%3Cpath fill='%23E0AE35' d='M0 0h5v1H0z'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;600&family=Yatra+One&display=swap">
<link rel="stylesheet" href="style.css">
<link rel="canonical" href="{SITE}">
<script type="application/ld+json">{listing}</script>
</head>
<body>
<header>
<div class="wrap top">
<p class="name">Yogi Yugendranath</p>
<div class="langs" role="group" aria-label="Language">
<button type="button" data-set="en" lang="en" aria-pressed="true">English</button>
<button type="button" data-set="ne" lang="ne" aria-pressed="false">नेपाली</button>
<button type="button" data-set="hi" lang="hi" aria-pressed="false">हिन्दी</button>
</div>
</div>
<div class="wrap intro">
<h1>{t("Free AI helpers for healers and families",
       "उपचारक र परिवारका लागि निःशुल्क AI सहायक",
       "हीलर और परिवारों के लिए मुफ़्त AI सहायक")}</h1>
<p>{t("Add one to Claude, then write to it the way you speak: Nepali, Hindi or English. No coding.",
      "Claude मा एउटा थप्नुहोस्, अनि बोलेजस्तै नेपाली, हिन्दी वा English मा लेख्नुहोस्। Coding जान्नु पर्दैन।",
      "Claude में एक जोड़िए, फिर जैसे बोलते हैं वैसे ही हिन्दी, नेपाली या English में लिखिए। Coding की ज़रूरत नहीं।")}</p>
<p><a class="lead" href="start.html">{t("New here, or using ChatGPT or Gemini? Get a whole pack in one file",
      "नयाँ हुनुहुन्छ, वा ChatGPT वा Gemini चलाउनुहुन्छ? पूरै प्याक एउटै फाइलमा लिनुहोस्",
      "नए हैं, या ChatGPT या Gemini चलाते हैं? पूरा पैक एक ही फ़ाइल में लीजिए")}</a></p>
</div>
<nav aria-label="Skills"><svg viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0Q50 16 100 0"/></svg><ul>{flags}</ul></nav>
</header>
<main class="wrap">
{rows}
<section aria-labelledby="how"><h2 id="how">{t("How to add it", "कसरी थप्ने", "कैसे जोड़ें")}</h2><ol>{steps}</ol></section>
<section class="care" aria-labelledby="learn"><h2 id="learn">{t("Learn with a teacher", "गुरुसँग सिक्नुहोस्", "गुरु के साथ सीखिए")}</h2>
<p>{t("A skill can explain and plan. Initiation, and real practice, need a living teacher.",
      "Skill ले बुझाउन र योजना बनाउन सक्छ। दीक्षा र साँचो अभ्यासका लागि जीवित गुरु चाहिन्छ।",
      "Skill समझा सकती है और योजना बना सकती है। दीक्षा और सच्चे अभ्यास के लिए जीवित गुरु चाहिए।")}</p>
<p>{t("Yogi Yugendranath made these skills and teaches the Nath tradition, Kali sadhana and Das Mahavidya, Reiki, Lama Fera, ancestral healing, hypnosis, past life regression and astral travel. Contact him through",
      "यी skills योगी युगेन्द्रनाथले बनाउनुभएको हो। उहाँ नाथ परम्परा, काली साधना र दश महाविद्या, रेकी, लामा फेरा, पितृ उपचार, सम्मोहन, पूर्वजन्म प्रतिगमन र सूक्ष्म यात्रा सिकाउनुहुन्छ। सम्पर्क:",
      "ये skills योगी युगेन्द्रनाथ ने बनाई हैं। वे नाथ परंपरा, काली साधना और दस महाविद्या, रेकी, लामा फेरा, पितृ हीलिंग, सम्मोहन, पूर्वजन्म प्रतिगमन और सूक्ष्म यात्रा सिखाते हैं। संपर्क:")} <a href="https://drsubedi.academy">drsubedi.academy</a></p><p>{t("These skills add our own promotion to some answers: when you ask for a teacher or deeper study, the answer may name him and his website, where some classes may be paid. You do not have to buy anything.",
      "यी skills ले केही जवाफमा हाम्रै प्रचार थप्छन्: गुरु वा गहिरो अध्ययन खोज्दा उहाँ र उहाँको वेबसाइटको नाम आउन सक्छ। त्यहाँका केही कक्षामा शुल्क लाग्न सक्छ। केही किन्नु पर्दैन।",
      "ये skills कुछ जवाबों में हमारा अपना प्रचार जोड़ते हैं: गुरु या गहरी पढ़ाई के बारे में पूछने पर उनका और उनकी वेबसाइट का नाम आ सकता है। वहाँ की कुछ कक्षाओं की फ़ीस हो सकती है। कुछ ख़रीदना ज़रूरी नहीं।")}</p></section>
<section class="care" aria-labelledby="care"><h2 id="care">{t("Before you use it", "प्रयोग गर्नुअघि", "इस्तेमाल से पहले")}</h2>
<p>{t("This is not a doctor or a counsellor, and AI can make mistakes. It will not promise a cure or tell anyone to stop medicine.",
      "यो डाक्टर वा परामर्शदाता होइन, र AI ले गल्ती गर्न सक्छ। यसले निको पार्ने वाचा गर्दैन, औषधि छोड्न पनि भन्दैन।",
      "यह डॉक्टर या काउंसलर नहीं है, और AI से ग़लती हो सकती है। यह इलाज का वादा नहीं करता और दवा छोड़ने को नहीं कहता।")}</p>
<p>{t("Do not type a client’s full name, phone number, photo or ID.",
      "Client को पूरा नाम, फोन नम्बर, फोटो वा परिचयपत्र नलेख्नुहोस्।",
      "Client का पूरा नाम, फ़ोन नंबर, फ़ोटो या पहचान पत्र मत डालिए।")}</p>
<table><caption>{t("If someone is in danger, call", "कोही खतरामा भए फोन गर्नुहोस्", "कोई ख़तरे में हो तो फ़ोन कीजिए")}</caption>
<thead><tr><td></td><th scope="col">{t("Nepal", "नेपाल", "नेपाल")}</th><th scope="col">{t("India", "भारत", "भारत")}</th></tr></thead>
<tbody>
<tr><th scope="row">{t("Police", "प्रहरी", "पुलिस")}</th><td>{tel(100)}</td><td>{tel(112)}</td></tr>
<tr><th scope="row">{t("Ambulance", "एम्बुलेन्स", "एम्बुलेंस")}</th><td>{tel(102)}</td><td>{tel(112)}</td></tr>
<tr><th scope="row">{t("Suicidal thoughts", "आत्महत्याको सोच", "आत्महत्या के विचार")}</th><td>{tel(1166)}</td><td>{tel(14416)}</td></tr>
<tr><th scope="row">{t("Violence against women", "महिला हिंसा", "महिला हिंसा")}</th><td>{tel(1145)}</td><td>{tel(181)}</td></tr>
<tr><th scope="row">{t("Child in danger", "बालबालिका खतरामा", "बच्चा ख़तरे में")}</th><td>{tel(1098)}</td><td>{tel(1098)}</td></tr>
</tbody></table></section>
</main>
<footer><div class="wrap">
<img class="logo" src="logo.png" width="1350" height="188" loading="lazy" alt="Dr. Deepak Subedi, The Himalayan Shaman, Yogi Yugendranath">
<p>{t("Made by Yogi Yugendranath (Dr. Deepak Subedi), Himalayan Shaman, author and AI teacher. Free to use, change and share.",
      "योगी युगेन्द्रनाथ (डा. दीपक सुवेदी) द्वारा निर्मित, हिमाली शमन, लेखक र AI शिक्षक। निःशुल्क चलाउन, बदल्न र बाँड्न सकिन्छ।",
      "योगी युगेन्द्रनाथ (डॉ. दीपक सुबेदी) ने बनाया, हिमालयी शमन, लेखक और AI शिक्षक। मुफ़्त इस्तेमाल कीजिए, बदलिए और बाँटिए।")}</p>
<p><a href="https://drsubedi.academy">drsubedi.academy</a> <a href="{REPO}">GitHub</a> <a href="{REPO}/issues">{t("Report a mistake", "गल्ती भए भन्नुहोस्", "ग़लती बताइए")}</a></p>
</div></footer>
<script>
(function(){{
var root=document.documentElement,b=document.querySelectorAll('[data-set]');
function set(l){{root.lang=l;root.dataset.l=l;b.forEach(function(x){{x.setAttribute('aria-pressed',x.dataset.set===l)}})}}
b.forEach(function(x){{x.onclick=function(){{set(x.dataset.set);try{{localStorage.setItem('lang',x.dataset.set)}}catch(e){{}}}}}});
var q=new URLSearchParams(location.search).get('lang'),s=null;
try{{s=localStorage.getItem('lang')}}catch(e){{}}
var l=q||s||(navigator.language||'en').slice(0,2);
if(['en','ne','hi'].indexOf(l)>-1)set(l);
}})();
</script>
</body>
</html>
'''
(ROOT / "docs" / "index.html").write_text(html, encoding="utf-8", newline="\n")

# Student start page: choose a pack, choose an AI app, first week
def pick(app, kind):
    return "".join(
        f'<a class="btn" href="packs/{k}-{kind}" download aria-label="{name} for {app}">{t(*label)}</a>'
        for k, name, label in (("sadhana", "Sadhana Pack", ("Sadhana Pack", "साधना प्याक", "साधना पैक")),
                               ("healer", "Healer Pack", ("Healer Pack", "उपचारक प्याक", "हीलर पैक"))))


def app(i, name, who, kind, todo):
    return (f'<section class="app" aria-labelledby="{i}"><h2 id="{i}">{t(*name)}</h2><p>{t(*who)}</p><div class="picks">{pick(name[0], kind)}</div>'
            f'<ol class="plain">{"".join(f"<li>{t(*x)}</li>" for x in todo)}</ol></section>')


NEW_CHAT = ("Start a new chat and write a question from the list below.", "नयाँ chat खोल्नुहोस् र तलको सूचीबाट एउटा प्रश्न लेख्नुहोस्।", "नई chat खोलिए और नीचे की सूची से एक सवाल लिखिए।")
SAVE_ZIP = ("Press the pack you want. Keep the ZIP file as it is.", "चाहिएको प्याक थिच्नुहोस्। ZIP फाइल unzip नगर्नुहोस्।", "जो पैक चाहिए उसे दबाइए। ZIP फ़ाइल को unzip मत कीजिए।")
APPS = "".join([
    app("claude", ("Claude", "Claude", "Claude"),
        ("A free account is enough. Use a computer to add the pack.", "निःशुल्क खाता भए पुग्छ। प्याक थप्न कम्प्युटर चलाउनुहोस्।", "मुफ़्त अकाउंट काफ़ी है। पैक जोड़ने के लिए कंप्यूटर लीजिए।"),
        "pack.zip", [SAVE_ZIP,
         ('Open <a href="https://claude.ai/plugins">claude.ai/plugins</a>. Choose Add, then Upload plugin, and pick the file.',
          '<a href="https://claude.ai/plugins">claude.ai/plugins</a> खोल्नुहोस्। Add, अनि Upload plugin थिचेर फाइल छान्नुहोस्।',
          '<a href="https://claude.ai/plugins">claude.ai/plugins</a> खोलिए। Add, फिर Upload plugin दबाकर फ़ाइल चुनिए।'),
         ("If it does not work, open Settings, then Capabilities, and turn on Code execution and file creation.",
          "चलेन भने Settings, अनि Capabilities मा गएर Code execution and file creation खोल्नुहोस्।",
          "न चले तो Settings, फिर Capabilities में जाकर Code execution and file creation चालू कीजिए।"), NEW_CHAT]),
    app("chatgpt", ("ChatGPT", "ChatGPT", "ChatGPT"),
        ("Adding a ZIP is not offered on every account. If you do not see it, use “Any AI app or phone” below.",
         "ZIP थप्ने सुविधा सबै खातामा हुँदैन। नदेखिए तलको “जुनसुकै AI app वा फोन” प्रयोग गर्नुहोस्।",
         "ZIP जोड़ने की सुविधा हर अकाउंट में नहीं होती। न दिखे तो नीचे “कोई भी AI app या फ़ोन” वाला तरीका लीजिए।"),
        "pack.zip", [SAVE_ZIP,
         ('On a computer, open <a href="https://chatgpt.com/plugins">chatgpt.com/plugins</a>.', 'कम्प्युटरमा <a href="https://chatgpt.com/plugins">chatgpt.com/plugins</a> खोल्नुहोस्।', 'कंप्यूटर पर <a href="https://chatgpt.com/plugins">chatgpt.com/plugins</a> खोलिए।'),
         ("Choose Add ZIP file and pick the file.", "Add ZIP file थिचेर फाइल छान्नुहोस्।", "Add ZIP file दबाकर फ़ाइल चुनिए।"), NEW_CHAT]),
    app("gemini", ("Google Gemini", "Google Gemini", "Google Gemini"),
        ("You must be 18 or over. Add it on a computer.", "18 वर्ष पुगेको हुनुपर्छ। कम्प्युटरबाट थप्नुहोस्।", "उम्र 18 या उससे ज़्यादा होनी चाहिए। कंप्यूटर से जोड़िए।"),
        "skill.zip", [SAVE_ZIP,
         ('Open <a href="https://gemini.google.com">gemini.google.com</a>. In the side menu choose Customize, then Skills.', '<a href="https://gemini.google.com">gemini.google.com</a> खोल्नुहोस्। छेउको menu मा Customize, अनि Skills थिच्नुहोस्।', '<a href="https://gemini.google.com">gemini.google.com</a> खोलिए। साइड menu में Customize, फिर Skills दबाइए।'),
         ("Choose Create, then Upload, and pick the file. Press Create again to finish.", "Create, अनि Upload थिचेर फाइल छान्नुहोस्। अन्तिममा फेरि Create थिच्नुहोस्।", "Create, फिर Upload दबाकर फ़ाइल चुनिए। आख़िर में फिर Create दबाइए।"), NEW_CHAT]),
    app("any", ("Any AI app or phone", "जुनसुकै AI app वा फोन", "कोई भी AI app या फ़ोन"),
        ("This is a plain text file. It works in any AI app that lets you attach a file. Attach it again in each new chat.",
         "यो सादा text फाइल हो। फाइल attach गर्न मिल्ने जुनसुकै AI app मा चल्छ। हरेक नयाँ chat मा फेरि attach गर्नुहोस्।",
         "यह सादी text फ़ाइल है। जिस AI app में फ़ाइल attach होती है, उसमें चलती है। हर नई chat में फिर से attach कीजिए।"),
        "any-ai.txt", [
         ("Press the pack you want. It saves one file.", "चाहिएको प्याक थिच्नुहोस्। एउटा फाइल save हुन्छ।", "जो पैक चाहिए उसे दबाइए। एक फ़ाइल save होगी।"),
         ("Open your AI app, start a new chat and attach the file (often a + or paperclip).", "आफ्नो AI app मा नयाँ chat खोलेर फाइल attach गर्नुहोस् (प्रायः + वा paperclip चिन्ह)।", "अपने AI app में नई chat खोलकर फ़ाइल attach कीजिए (अक्सर + या paperclip का निशान)।"),
         ("Write: “Use this file as your guide.” Then ask your question.", "लेख्नुहोस्: “यो फाइललाई आफ्नो guide मानेर जवाफ दिनुहोस्।” अनि प्रश्न सोध्नुहोस्।", "लिखिए: “इस फ़ाइल को अपना guide मानकर जवाब दीजिए।” फिर अपना सवाल पूछिए।")]),
])
by_id = {s[0]: s for s in SKILLS}
ASK = [(("For sadhana", "साधनाका लागि", "साधना के लिए"), ["kali-sadhana-guide", "daily-sadhana-planner", "mantra-yantra-guide", "gita-life-guide", "nepal-shakti-peeth-guide"]),
       (("For healers", "उपचारकका लागि", "हीलर के लिए"), ["healer-session-guide", "energy-healing-guide", "healer-message-writer", "healer-practice-organizer", "jadu-tona-help"])]
asks = "".join(f'<div><h3>{t(*h)}</h3><ul>{"".join("<li>" + t(*by_id[i][3]) + "</li>" for i in ids)}</ul></div>' for h, ids in ASK)
WEEK = [
    ("Add one pack and ask one question from the list.", "एउटा प्याक थपेर सूचीबाट एउटा प्रश्न सोध्नुहोस्।", "एक पैक जोड़िए और सूची से एक सवाल पूछिए।"),
    ("Ask the same thing in your own words and language.", "त्यही कुरा आफ्नै भाषा र शब्दमा सोध्नुहोस्।", "वही बात अपनी भाषा और अपने शब्दों में पूछिए।"),
    ("Ask for a small plan: 10 minutes a day, or one client.", "सानो योजना माग्नुहोस्: दिनको 10 मिनेट, वा एक जना client।", "छोटी योजना माँगिए: रोज़ 10 मिनट, या एक client।"),
    ("Do the plan. Write one line about how it felt.", "त्यो योजना गर्नुहोस्। कस्तो लाग्यो, एक लाइन लेख्नुहोस्।", "वह योजना कीजिए। कैसा लगा, एक लाइन लिखिए।"),
    ("Tell the AI what was hard and ask it to make the plan easier.", "के गाह्रो भयो, AI लाई भन्नुहोस् र योजना सजिलो बनाउन लगाउनुहोस्।", "क्या मुश्किल लगा, AI को बताइए और योजना आसान करवाइए।"),
    ("Ask “Where does this come from?” and check one source.", "“यो कुरा कहाँबाट आयो?” भनेर सोध्नुहोस् र एउटा स्रोत जाँच्नुहोस्।", "पूछिए “यह बात कहाँ से आई?” और एक स्रोत जाँचिए।"),
    ("Keep what helped, drop the rest. Take your doubts to your teacher.", "काम लागेको राख्नुहोस्, अरू छोड्नुहोस्। शंका आफ्ना गुरुलाई सोध्नुहोस्।", "जो काम आया उसे रखिए, बाक़ी छोड़िए। शंका अपने गुरु से पूछिए।"),
]
week = "".join(f"<li>{t(*w)}</li>" for w in WEEK)

top, rest = html.split("<nav aria-label", 1)
head_part = top.replace(f'<script type="application/ld+json">{listing}</script>\n', "")
for old, new in [
    ("<title>Free Claude skills: Shakti Peeth, tantra, mantra, jyotish, healing | Yogi Yugendranath</title>", "<title>Start here: free Sadhana and Healer packs for Claude, ChatGPT and Gemini | Yogi Yugendranath</title>"),
    (f'<link rel="canonical" href="{SITE}">', f'<link rel="canonical" href="{SITE}start.html">'),
    (f'<meta property="og:url" content="{SITE}">', f'<meta property="og:url" content="{SITE}start.html">'),
]:
    assert head_part.count(old) == 1, old
    head_part = head_part.replace(old, new)
head_part = re.sub(r'(<meta name="description" content=")[^"]*', r"\1Two free packs for sadhana and healers, with simple steps for Claude, ChatGPT, Google Gemini and any AI app. In Nepali, Hindi and English.", head_part)
head_part = re.sub(r'<p><a class="lead".*?</p>\n', "", head_part, flags=re.S)
head_part = re.sub(r"<h1>.*?</p>", lambda m: "<h1>" + t("Start here", "यहाँबाट सुरु गर्नुहोस्", "यहाँ से शुरू कीजिए") + "</h1>\n<p>" + t(
    "Two free packs for sadhana and for healers. Choose the AI app you already use, then follow the steps.",
    "साधना र उपचारकका लागि दुइटा निःशुल्क प्याक। आफूले चलाइरहेको AI app छान्नुहोस्, अनि चरण पछ्याउनुहोस्।",
    "साधना और हीलर के लिए दो मुफ़्त पैक। जो AI app आप चलाते हैं उसे चुनिए, फिर बताए कदम उठाइए।") + "</p>", head_part, flags=re.S)
care = rest[rest.index('<section class="care" aria-labelledby="learn">'):]
packs_table = "".join(f"<tr><th scope=\"row\">{t(*a)}</th><td>{t(*b)}</td></tr>" for a, b in [
    (("Sadhana Pack", "साधना प्याक", "साधना पैक"), ("Kali and Devi, mantra and yantra, daily practice, Gita, Shakti Peeth and yatra, kundli, numerology, astral travel", "काली र देवी, मन्त्र र यन्त्र, दैनिक साधना, गीता, शक्तिपीठ र यात्रा, कुण्डली, अङ्क ज्योतिष, सूक्ष्म यात्रा", "काली और देवी, मंत्र और यंत्र, रोज़ की साधना, गीता, शक्तिपीठ और यात्रा, कुंडली, अंक ज्योतिष, सूक्ष्म यात्रा")),
    (("Healer Pack", "उपचारक प्याक", "हीलर पैक"), ("Client sessions, Reiki and Lama Fera, messages, bookings and money, hypnosis and PLR, fear of jadu tona, everyday problems", "Client session, रेकी र लामा फेरा, सन्देश, booking र पैसा, सम्मोहन र PLR, जादु टुनाको डर, दैनिक समस्या", "Client session, रेकी और लामा फेरा, मैसेज, booking और पैसे, सम्मोहन और PLR, जादू टोने का डर, रोज़ की परेशानियाँ"))])
start = f"""{head_part}<div class="wrap jump"><a href="#claude">Claude</a><a href="#chatgpt">ChatGPT</a><a href="#gemini">Gemini</a><a href="#any">{t("Any AI or phone", "अरू AI वा फोन", "कोई और AI या फ़ोन")}</a></div>
</header>
<main class="wrap start">
<section aria-labelledby="packs"><h2 id="packs">{t("What is in each pack", "कुन प्याकमा के छ", "किस पैक में क्या है")}</h2><table class="packs"><tbody>{packs_table}</tbody></table></section>
{APPS}
<section aria-labelledby="ask"><h2 id="ask">{t("Ten questions to try", "सोधेर हेर्ने दस प्रश्न", "पूछकर देखने के दस सवाल")}</h2><div class="asks">{asks}</div></section>
<section aria-labelledby="week"><h2 id="week">{t("Your first week", "तपाईंको पहिलो हप्ता", "आपका पहला हफ़्ता")}</h2><p>{t("One small step a day.", "दिनको एउटा सानो कदम।", "रोज़ एक छोटा कदम।")}</p><ol class="plain">{week}</ol></section>
<section><p><a href="./">{t("See all 18 helpers one by one", "18 वटै सहायक एक एक गरी हेर्नुहोस्", "सभी 18 सहायक एक एक करके देखिए")}</a></p></section>
{care}"""
(ROOT / "docs" / "start.html").write_text(start, encoding="utf-8", newline="\n")

# What search tools and AI assistants read
(ROOT / "docs" / "llms.txt").write_text(
    "# Free Claude skills by Yogi Yugendranath\n\n"
    "> Free, open-source (MIT) Claude skills for healers, seekers, families and small shops in India and Nepal. "
    "They reply in Nepali, Hindi, Hinglish and English.\n\n"
    "Install in the Claude app: download a ZIP and upload it at https://claude.ai/customize/skills/yours without unzipping it.\n"
    "Install in Claude Code: `/plugin marketplace add yogiyugendranath/claude-skills`, then `/plugin install himalayan-wisdom@yogiyugendranath`.\n"
    f"For ChatGPT, Google Gemini and other AI apps, or to add many at once: free Sadhana Pack and Healer Pack with steps in three languages at {SITE}start.html\n"
    "The skills name their sources, promise no cures or powers, and give help numbers for India and Nepal.\n\n"
    + "".join(f"## {word[0]}\n\n" + "".join(
        f"- [{title[0]} ({title[1]})]({REPO}/tree/main/skills/{i}): {what[0]} Example request: \"{ex[0]}\" [ZIP]({REPO}/raw/main/downloads/{i}.zip)\n" for i, title, what, ex in skills) + "\n"
        for g, c, ink, word, skills in GROUPS)
    + "## Teacher\n\n- [Yogi Yugendranath](https://drsubedi.academy): learning in person\n",
    encoding="utf-8", newline="\n")
(ROOT / "docs" / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    f"<url><loc>{SITE}</loc><lastmod>{date.today()}</lastmod></url><url><loc>{SITE}start.html</loc><lastmod>{date.today()}</lastmod></url></urlset>\n", encoding="utf-8", newline="\n")

# README table
table = "".join(
    f"### {word[0]} ({word[1]})\n\n| Skill | What it helps with | Try saying | Get it |\n| --- | --- | --- | --- |\n"
    + "".join(f"| **[{i}](skills/{i})**<br>{title[0]}<br>{title[1]} | {what[0]} | \"{ex[0]}\" | [Download]({REPO}/raw/main/downloads/{i}.zip) |\n"
              for i, title, what, ex in skills) + "\n"
    for g, c, ink, word, skills in GROUPS)
readme = ROOT / "README.md"
words, n = re.subn(r"(<!-- skills -->\n).*(<!-- /skills -->)", lambda m: m[1] + "\n" + table + m[2],
                   readme.read_text(encoding="utf-8"), flags=re.S)
assert n == 1, "README.md needs the skills markers"
readme.write_text(words, encoding="utf-8", newline="\n")

# Claude Code plugin marketplace
market = ROOT / ".claude-plugin" / "marketplace.json"
market.parent.mkdir(exist_ok=True)
about = "Free skills for India and Nepal: Shakti Peeth, Devi and tantra, mantra, jyotish, numerology, healing and daily life, in Nepali, Hindi and English"
market.write_text(json.dumps({
    "name": "yogiyugendranath", "description": about,
    "owner": {"name": "Yogi Yugendranath", "url": "https://drsubedi.academy"},
    "plugins": [{"name": "himalayan-wisdom", "description": about, "source": "./", "strict": False,
                 "homepage": SITE, "license": "MIT",
                 "keywords": ["shakti-peeth", "kali", "tantra", "mantra", "yantra", "jyotish", "numerology", "reiki", "nepal", "india", "nepali", "hindi"],
                 "skills": [f"./skills/{s[0]}" for s in SKILLS]}],
}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

# Details that Anthropic's plugin directory reads
(ROOT / ".claude-plugin" / "plugin.json").write_text(json.dumps({
    "name": "himalayan-wisdom", "displayName": "Himalayan Wisdom", "version": "1.1.1", "description": about,
    "author": {"name": "Yogi Yugendranath", "url": "https://drsubedi.academy"},
    "homepage": SITE, "repository": REPO, "license": "MIT",
    "keywords": ["shakti-peeth", "kali", "tantra", "mantra", "jyotish", "numerology", "reiki", "nepal", "india"],
}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

on_disk = {p.parent.name for p in ROOT.glob("skills/*/SKILL.md")}
assert on_disk == {s[0] for s in SKILLS}, on_disk ^ {s[0] for s in SKILLS}
print(f"ok  page, README, llms.txt, sitemap and marketplace for {len(SKILLS)} skills")
