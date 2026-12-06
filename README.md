# ByteSized_

**Fun facts and fundamentals for tech, cybersecurity and networking, built for cyber students.**

💡 **Idea by Brecon** · 💻 **Code by Claude** (Anthropic)

![ByteSized screenshot](docs/screenshot.png)

**Live site:** `https://YOUR-USERNAME.github.io/bytesized/` *(replace once GitHub Pages is on; see below)*

ByteSized is a single-page study app. It turns networking and security fundamentals into short lessons, games, hands-on labs and exam practice, with points, levels, badges and a daily study streak to keep you coming back. It's one `index.html` file with no frameworks, no build step and no server.

---

## Features

| Area | What's inside |
| --- | --- |
| ⚡ **Fun Facts** | 40+ verified tech, cyber and networking facts, plus a **daily challenge** that's the same for everyone each day |
| 📚 **Learn** | 17 short lessons: OSI model (interactive), IP addressing, ports, TCP vs UDP, DNS, DHCP and ARP, a subnetting cheat sheet, Wi-Fi, cables, troubleshooting commands, VPNs and VLANs, the CIA triad, encryption, threats and defenses |
| 🎓 **Cert Prep** | Network+ (N10-009), Security+ (SY0-801) and A+ (220-1201 / 220-1202): domain weights, readiness tracking per domain, timed **practice exams**, "explain it back" understanding checks, a study plan and a career corner |
| 🧪 **Labs** | Phishing Spotter, 12-level **Mini CTF**, Password Lab, Crypto Playground (Base64, hex, Caesar, Vigenère, SHA-256), SOC Analyst simulator, Firewall Rule Builder |
| 🕹️ **Arcade** | Spaced-repetition **flashcards**, Port Match, OSI Stacker, Which Layer?, Terminal Simulator, Subnet Speed Run, Boss Battle |
| 🛰️ **Packet Journey** | An animated step-through of what happens when you visit a website |
| 🔁 **Converter** | Decimal, binary, hex and octal converter, plus an IPv4 subnet calculator and binary practice |
| 🧠 **Quiz** | Mixed, Networking, Cyber, A+ and custom rounds, with every answer explained (including why the wrong options are wrong) and a "review mistakes" mode |
| 👤 **Profile** | 18 badges, stats, light/dark theme, text size, reduce motion, and **backup and restore** with a progress code |
| 👩‍🏫 **For classes** | Instructor **question packs** (paste-in format) and an optional class leaderboard *(claude.ai only; see notes)* |

---

## Run it

No install needed:

1. Download or clone this repository.
2. Double-click `index.html` to open it in any modern browser.

Progress (XP, badges, flashcard boxes and so on) is saved in your browser's `localStorage`.

## Publish it free with GitHub Pages

1. Push this folder to a **public** GitHub repository. `docs/BUILD_GUIDE.md` Step 43 shows how to do it from VS Code, and Step 42 shows the website and command-line options.
2. In the repo, go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, then branch `main` and folder `/ (root)`, and click **Save**.
4. After a minute or two the site is live at `https://YOUR-USERNAME.github.io/bytesized/`. Paste that link at the top of this README.

## Project structure

```
bytesized/
├── index.html            # the whole app (HTML + CSS + JavaScript)
├── README.md             # this file
├── LICENSE               # MIT license
├── .nojekyll             # tells GitHub Pages to serve files as-is
├── docs/
│   ├── BUILD_GUIDE.md    # 43-step guide explaining how every feature is built
│   └── screenshot.png
└── extras/
    └── bytesized.py      # bonus: a terminal version in Python
```

## Learn how it's built

[`docs/BUILD_GUIDE.md`](docs/BUILD_GUIDE.md) walks through the app in 13 phases and 43 steps, from a blank HTML file to spaced repetition, subnet math, safe handling of user input and publishing. Each step has the key code and a "Why it works" explanation.

## Notes

- **Class leaderboard and cloud save** use a shared database that is only available when the app runs as a shared page on claude.ai. On GitHub Pages (or when opened as a local file) those two features are hidden automatically, and everything else works.
- Progress on different websites (claude.ai vs GitHub Pages) is stored separately. Use **Profile → Backup & restore** to move it.
- Built with plain HTML, CSS and JavaScript. Fonts load from Google Fonts. Hashing uses the browser's built-in Web Crypto API.

---

## Disclaimer

- **For learning only.** ByteSized is a free study aid. It is not official training material and comes with no guarantee that you'll pass any exam.
- **Not affiliated.** ByteSized is not affiliated with, sponsored by or endorsed by CompTIA, Cisco or any other organization named in the app. Their names are used only to describe their exams and resources. CompTIA, A+, Network+, Security+, CySA+ and PenTest+ are trademarks of CompTIA, Inc. CCNA is a trademark of Cisco Systems, Inc.
- **Exam details change.** Exam codes, domains, weights and passing scores were checked on comptia.org in November 2026. Always confirm with the official exam objectives before you book.
- **Practice questions are original.** They're written to teach the concepts and are not real exam questions.
- **Fictional examples.** The companies, people, email addresses and domains in the Labs are made up, and most IP addresses come from ranges reserved for documentation. Terminal Sim output is simulated.
- **Hack ethically.** Only test systems you own or have written permission to test.
- **Your data stays with you.** Progress is saved in your browser. Nothing you type in the Labs (passwords included) leaves the page.

## Credits

- **Idea, direction and testing:** Brecon
- **Code and build guide:** Claude (Anthropic)

## License

Released under the [MIT License](LICENSE): you're free to use, change and share it, as long as the copyright notice stays in.
