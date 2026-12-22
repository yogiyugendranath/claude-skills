![Free AI helpers for healers and families](docs/banner.png)

# Claude Skills for Healers and Everyday Life

Free skills for Claude, made for healers, spiritual teachers and ordinary people in **India and Nepal**. No coding needed. Write to them in **Nepali, Hindi, Hinglish or English**.

**[Open the easy download page](https://yogiyugendranath.github.io/claude-skills/)**, with big buttons in all three languages.

Made by [Yogi Yugendranath (Dr. Deepak Subedi)](https://github.com/yogiyugendranath).

[नेपाली](#नेपालीमा) · [हिन्दी](#हिन्दी-में) · [Install](#how-to-install) · [Safety](#please-read-safety)

## The skills

A skill is a small folder of instructions that teaches Claude to do one job well. You add it once, and Claude uses it when the job comes up.

| Skill | What it helps with | Try saying | Get it |
| --- | --- | --- | --- |
| **healer-session-guide** | Client questions, consent, safety check, session notes, aftercare | "I have a new client tomorrow who cannot sleep. What should I ask?" | [Download](https://github.com/yogiyugendranath/claude-skills/raw/main/downloads/healer-session-guide.zip) |
| **healer-message-writer** | WhatsApp replies, posts and class notices, without false cure claims | "Write a WhatsApp notice in Nepali for my free Sunday meditation class" | [Download](https://github.com/yogiyugendranath/claude-skills/raw/main/downloads/healer-message-writer.zip) |
| **healer-practice-organizer** | Bookings, income and expenses, fees, weekly plan | "Make this week's accounts: Sita 1500 paid, Ram 2000 pending, rent 4000" | [Download](https://github.com/yogiyugendranath/claude-skills/raw/main/downloads/healer-practice-organizer.zip) |
| **everyday-problem-guide** | Calm, practical steps for family, money, exam, work and grief worries | "My father wants me to marry now, but I want to study. How do I talk to him?" | [Download](https://github.com/yogiyugendranath/claude-skills/raw/main/downloads/everyday-problem-guide.zip) |
| **daily-sadhana-planner** | A small daily practice that fits your time, family and health | "I have 10 minutes in the morning. Make me a 21-day plan" | [Download](https://github.com/yogiyugendranath/claude-skills/raw/main/downloads/daily-sadhana-planner.zip) |

## How to install

**Claude app or website (easiest)**
1. Press **Download** above. Do not unzip the file.
2. Open [your skills page](https://claude.ai/customize/skills/yours). Choose **Add**, then **Upload skill**, and pick the file. If you only see **Upload plugin**, use that.
3. If Claude asks, turn on **Code execution and file creation** in Settings > Capabilities.
4. Start a new chat and type one of the examples above.

Claude says skills work on the free plan too. Menu names can change.

**Claude Code**: unzip the file and copy the skill's folder into `C:\Users\<your name>\.claude\skills` (Windows) or `~/.claude/skills` (Mac or Linux). Then restart Claude.

**Another AI app**: open the skill's `SKILL.md` and `references/safety.md`, copy the text of both, and paste it at the start of a chat. We have only tested these with Claude.

## नेपालीमा

यी सिपहरू (skills) उपचारक, आध्यात्मिक शिक्षक र सबैका लागि निःशुल्क छन्। माथिको **Download** थिच्नुहोस्, फाइल unzip नगर्नुहोस्, अनि Claude को [skills पेज](https://claude.ai/customize/skills/yours) मा गएर **Upload skill** गर्नुहोस्। त्यसपछि नेपालीमै लेख्नुहोस्, जस्तै: "भोलि नयाँ client आउँदै हुनुहुन्छ, के के सोध्ने?"

यो डाक्टरको विकल्प होइन। आकस्मिक अवस्थामा प्रहरी **100**, एम्बुलेन्स **102**, आत्महत्याको सोच आएमा **1166** मा फोन गर्नुहोस्।

## हिन्दी में

ये skills हीलर, आध्यात्मिक शिक्षक और आम लोगों के लिए मुफ़्त हैं। ऊपर **Download** दबाइए, फ़ाइल को unzip मत कीजिए, फिर Claude के [skills पेज](https://claude.ai/customize/skills/yours) पर जाकर **Upload skill** कीजिए। उसके बाद हिन्दी में ही लिखिए, जैसे: "कल नया client आ रहा है, क्या क्या पूछूँ?"

यह डॉक्टर का विकल्प नहीं है। आपात स्थिति में **112**, और मन बहुत परेशान हो या आत्महत्या का विचार आए तो **14416** पर फ़ोन कीजिए।

## Please read: safety

- These skills give general support. They are **not medical, mental health or legal advice**, and AI can make mistakes.
- They will not promise cures, tell anyone to stop medicine, or name anyone as a witch or sender of black magic. That is on purpose.
- Do not type a client's full name, phone number, photo or ID into an AI chat.
- Help numbers were checked on 22 December 2026. See [safety.md](shared/safety.md). If one is wrong, please open an Issue.

## Questions, ideas and corrections

Open an **Issue** in any of the three languages. Please do not share private client stories there, because Issues are public. Corrections to the Nepali and Hindi are very welcome.

To change a skill, edit its `SKILL.md` (or `shared/safety.md` for the safety text), then run `python tools/build.py` to check it and rebuild the downloads. The words on the download page are in `tools/build_page.py`.

Want to make your own skills? See [ai-classes-for-beginners](https://github.com/yogiyugendranath/ai-classes-for-beginners). If a skill helped you, press **Star** so others can find it.

## License

Free to use, share and change under the [MIT License](LICENSE).
