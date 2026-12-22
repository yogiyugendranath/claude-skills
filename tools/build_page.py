"""Build docs/index.html (the download page) in English, Nepali and Hindi.

Run:  python tools/build_page.py
Edit the words here, not in docs/index.html.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/yogiyugendranath/claude-skills"
SITE = "https://yogiyugendranath.github.io/claude-skills/"


def t(en, ne, hi):
    return f'<span lang="en">{en}</span><span lang="ne">{ne}</span><span lang="hi">{hi}</span>'


# id, flag colour, flag text colour, flag word, title, what it does, example
SKILLS = [
    ("healer-session-guide", "#2A6496", "#fff",
     ("Session", "सत्र", "सेशन"),
     ("Look after a client well", "Client को राम्रो हेरचाह", "क्लाइंट की अच्छी देखभाल"),
     ("Questions to ask, consent, safety check, notes and aftercare.",
      "के सोध्ने, सहमति, सुरक्षा जाँच, टिपोट र पछिको हेरचाह।",
      "क्या पूछें, सहमति, सुरक्षा जाँच, नोट्स और बाद की देखभाल।"),
     ("A new client who cannot sleep is coming tomorrow. What should I ask?",
      "भोलि निद्रा नलाग्ने नयाँ client आउँदै हुनुहुन्छ। के के सोध्ने?",
      "कल एक नया client आ रहा है जिसे नींद नहीं आती। क्या क्या पूछूँ?")),
    ("healer-message-writer", "#F8F1E4", "#351018",
     ("Message", "सन्देश", "मैसेज"),
     ("Write messages people trust", "भरोसा लाग्ने सन्देश लेख्ने", "भरोसे वाले मैसेज लिखें"),
     ("WhatsApp replies, posts and class notices, without false cure claims.",
      "WhatsApp को जवाफ, पोस्ट र कक्षाको सूचना, निको पार्ने झूटा दाबी बिना।",
      "WhatsApp के जवाब, पोस्ट और क्लास की सूचना, इलाज के झूठे दावे के बिना।"),
     ("Write a WhatsApp notice for my free Sunday meditation class.",
      "आइतबारको निःशुल्क ध्यान कक्षाको WhatsApp सूचना लेखिदिनुहोस्।",
      "रविवार की मुफ़्त ध्यान क्लास के लिए WhatsApp सूचना लिख दीजिए।")),
    ("healer-practice-organizer", "#C2362F", "#fff",
     ("Accounts", "हिसाब", "हिसाब"),
     ("Keep work and money in order", "काम र पैसाको हिसाब", "काम और पैसों का हिसाब"),
     ("Bookings, income, expenses, fees and a weekly plan.",
      "Booking, आम्दानी, खर्च, शुल्क र हप्ताको योजना।",
      "बुकिंग, कमाई, खर्च, फ़ीस और हफ़्ते की योजना।"),
     ("Make this week's accounts: Sita paid 1500, Ram owes 2000, rent 4000.",
      "यो हप्ताको हिसाब बनाइदिनुहोस्: सीताले 1500 दिइन्, रामको 2000 बाँकी, भाडा 4000।",
      "इस हफ़्ते का हिसाब बना दीजिए: सीता ने 1500 दिए, राम के 2000 बाकी, किराया 4000।")),
    ("everyday-problem-guide", "#2F7048", "#fff",
     ("Problems", "समस्या", "समस्या"),
     ("Find the next step in a problem", "समस्यामा अर्को कदम भेट्टाउने", "समस्या में अगला कदम"),
     ("Family, money, marriage, exams, work and grief, one calm step at a time.",
      "परिवार, पैसा, विवाह, परीक्षा, काम र शोक, शान्त भएर एक एक कदम।",
      "परिवार, पैसा, शादी, परीक्षा, काम और शोक, शांति से एक एक कदम।"),
     ("My father wants me to marry now, but I want to study. How do I talk to him?",
      "बुबा अहिले नै बिहे गर भन्नुहुन्छ, म पढ्न चाहन्छु। कसरी कुरा गर्ने?",
      "पिताजी अभी शादी करने को कह रहे हैं, मैं पढ़ना चाहती हूँ। उनसे कैसे बात करूँ?")),
    ("daily-sadhana-planner", "#E0AE35", "#351018",
     ("Sadhana", "साधना", "साधना"),
     ("Build a small daily practice", "सानो दैनिक साधना", "छोटी सी रोज़ की साधना"),
     ("A routine that fits your time, family and health.",
      "तपाईंको समय, परिवार र स्वास्थ्यसँग मिल्ने दिनचर्या।",
      "आपके समय, परिवार और सेहत के हिसाब से दिनचर्या।"),
     ("I have 10 minutes in the morning. Make me a 21-day plan.",
      "बिहान मसँग 10 मिनेट छ। 21 दिनको योजना बनाइदिनुहोस्।",
      "सुबह मेरे पास 10 मिनट हैं। 21 दिन की योजना बना दीजिए।")),
]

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
    f'<li style="--c:{c};--ink:{ink}"><a href="#{i}">{t(*word)}</a></li>'
    for i, c, ink, word, *_ in SKILLS)
rows = "".join(f'''
<article id="{i}" style="--c:{c}">
<div><h3>{t(*title)}</h3><p>{t(*what)}</p>
<p class="try"><b>{t("Try writing:", "यसरी लेख्नुहोस्:", "ऐसे लिखिए:")}</b> {t(*(f"“{x}”" for x in ex))}</p></div>
<a class="btn" href="{REPO}/raw/main/downloads/{i}.zip" aria-label="Download {i}">{t("Download", "डाउनलोड", "डाउनलोड")}</a>
</article>''' for i, c, ink, word, title, what, ex in SKILLS)
steps = "".join(f"<li><h3>{t(*a)}</h3><p>{t(*b)}</p></li>" for a, b in STEPS)
tel = lambda n: f'<a href="tel:{n}">{n}</a>'

html = f'''<!DOCTYPE html>
<html lang="en" data-l="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Free AI helpers for healers | Yogi Yugendranath</title>
<meta name="description" content="Five free Claude skills for healers and families in India and Nepal, in Nepali, Hindi and English.">
<meta property="og:title" content="Free AI helpers for healers and families">
<meta property="og:description" content="Five free downloads for India and Nepal, in Nepali, Hindi and English.">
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
</div>
<nav aria-label="Skills"><svg viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0Q50 16 100 0"/></svg><ul>{flags}</ul></nav>
</header>
<main class="wrap">
<section aria-labelledby="pick"><h2 id="pick">{t("Choose what you need", "आफूलाई चाहिने छान्नुहोस्", "जो चाहिए वह चुनिए")}</h2>{rows}</section>
<section aria-labelledby="how"><h2 id="how">{t("How to add it", "कसरी थप्ने", "कैसे जोड़ें")}</h2><ol>{steps}</ol></section>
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
print("ok  docs/index.html")
