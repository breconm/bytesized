# ByteSized App: Step-by-Step Build Guide

First written November 2, 2026 · Last updated December 5, 2026

**Idea by Brecon · Code by Claude (Anthropic).** Updated December 5, 2026: Phases 7–13 now cover everything added in version 2, plus credits, a disclaimer and publishing to GitHub.

## Overview

ByteSized is a single-file web app that teaches tech, cybersecurity and networking through fun facts, short lessons, an animation, games, hands-on labs and exam prep. You will build it in 43 steps across 13 phases, using only HTML, CSS and JavaScript in one file called `index.html`. You don't need a server, a framework or any installs.

| Feature | What the user does | Main skill you learn | Phase |
| --- | --- | --- | --- |
| Fun Facts + Daily challenge | Gets random facts, answers one shared question a day | Arrays, randomness, seeded random | 4, 11 |
| Learn | Opens 17 lesson cards, filters Networking or Cyber | Rendering lists with `map()`, `find()` | 4 |
| Packet Journey | Steps a packet from laptop to server and back | State + positioning + CSS transitions | 4 |
| Converter | Converts number bases, calculates subnets, practices binary | Bitwise math, validation with regex | 7 |
| Quiz | Mixed, topic, A+, custom and "review mistakes" rounds | Shuffling, state machines, scoring | 4, 9 |
| Arcade | Flashcards, Port Match, OSI Stacker, Which Layer?, Terminal Sim, Speed Run, Boss Battle | Timers, spaced repetition, command parsing | 8 |
| Cert Prep | Network+, Security+ and A+ readiness, practice exams, explain-it-back | Weighted sampling, moving averages | 9 |
| Labs | Phishing Spotter, Mini CTF, Password Lab, Crypto Playground, SOC sim, Firewall Builder | Encoding, hashing, rule matching, safe HTML | 10 |
| Profile | Badges, stats, theme and text size, backup code | Feature checks, CSS themes, JSON + Base64 | 11 |
| Class features | Question packs, class leaderboard, cloud save | Input escaping, a shared database | 12 |
| XP, levels, streak | Earns points, climbs 6 levels, keeps a study streak | `localStorage`, `try/catch`, dates | 5, 9 |

**How to use this guide:** each step has the code to add, where it goes, and a "Why it works" explanation. Type the code yourself instead of pasting it, because that's how it sticks. Save and refresh your browser after every step so you see each piece come to life.

**The finished app:** open `index.html` from this repository, or the GitHub Pages site linked in the README.

## Before you start

Setup takes about 5 minutes. You need a code editor, a browser and one empty folder.

1. Install [VS Code](https://code.visualstudio.com/) (free).
2. Optional: in VS Code's Extensions panel, install **Live Server**. It reloads the browser every time you save.
3. Create a folder called `bytesized` and open it in VS Code (File > Open Folder).
4. Create a file called `index.html` in that folder.
5. To test, either right-click the file and choose **Open with Live Server**, or double-click `index.html` to open it in your browser and refresh after each save.
6. Optional but recommended: run `git init` in the folder and commit after each phase. This matches how you're building Recruiter Hub with GitHub and VS Code.

### How the three languages fit together

| Language | Job | Analogy | Where it lives in the file |
| --- | --- | --- | --- |
| HTML | Structure: what's on the page | The walls and rooms of a house | Inside `<body>` |
| CSS | Style: how it looks | Paint, furniture, lighting | Inside `<style>` in `<head>` |
| JavaScript | Behavior: what happens on click | The electricity and plumbing | Inside `<script>` at the end of `<body>` |

### The one pattern behind the whole app

Every feature in ByteSized follows the same loop, so once you've learned it once, you've learned it five times:

1. **Data:** content is stored in arrays of objects (facts, lessons, questions).
2. **State:** a few variables remember what's happening now (current question, score, which bits are on).
3. **Render:** a function reads the data and state and draws the HTML.
4. **Event:** a click changes the state, then calls render again.

If you know Python, data is like a list of dictionaries, and render functions are like functions that build and print a string.

## Phase 1: Skeleton and design tokens

At the end of this phase you have a dark page with the right fonts and colors, ready for content.

### Step 1: Create the page skeleton

Put this in `index.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ByteSized: Tech, Cyber & Networking</title>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <style>
    /* All CSS goes here */
  </style>
</head>
<body>
  <div class="wrap">
    <!-- All visible content goes here -->
  </div>
  <script>
    // All JavaScript goes here
  </script>
</body>
</html>
```

**Why it works:**

- `<!DOCTYPE html>` tells the browser to use modern HTML rules.
- `charset="UTF-8"` lets you use emoji and symbols such as 2³².
- The `viewport` meta tag makes the page fit phone screens instead of showing a zoomed-out desktop view.
- The Google Fonts link loads Inter for body text and JetBrains Mono for the "terminal" feel.
- The `<script>` tag goes at the **bottom** of `<body>`. The browser reads top to bottom, so by the time your JavaScript runs, every HTML element already exists and can be found.

### Step 2: Add design tokens and base styles

Inside `<style>`:

```css
:root {
  --bg: #0b1020;
  --panel: #121a30;
  --panel-2: #18223d;
  --line: #26314f;
  --text: #e6ebf5;
  --muted: #8f9bb8;
  --accent: #3ee6c1;
  --accent-2: #7aa2ff;
  --warn: #ffb547;
  --bad: #ff6b7a;
  --radius: 14px;
  --mono: "JetBrains Mono", ui-monospace, monospace;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Inter, system-ui, sans-serif;
  color: var(--text);
  background: radial-gradient(1200px 600px at 80% -10%, #1a2550 0%, transparent 60%), var(--bg);
  min-height: 100vh;
  line-height: 1.55;
}
button { font: inherit; color: inherit; cursor: pointer; }
.wrap { max-width: 980px; margin: 0 auto; padding: 20px 18px 60px; }
.card { background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); padding: 20px; }
.btn { background: var(--accent); color: #05221b; border: 0; border-radius: 10px; padding: 10px 18px; font-weight: 600; }
.btn.ghost { background: transparent; color: var(--text); border: 1px solid var(--line); }
.btn:disabled { opacity: .4; cursor: default; }
code { font-family: var(--mono); background: var(--panel-2); padding: 1px 6px; border-radius: 5px; color: var(--accent); }
```

**Why it works:**

- **CSS variables** (`--name`) are defined once in `:root` and used everywhere with `var(--name)`. To change the theme, you edit one line instead of hunting through 300.
- `box-sizing: border-box` makes padding count inside an element's width. Without it, a 100px box with 20px padding becomes 140px wide, which is a classic beginner headache.
- `button { font: inherit; }` stops buttons from using the browser's tiny default font.
- `.wrap` centers the content and caps its width so lines stay readable on wide screens.
- `.card`, `.btn` and `.btn.ghost` are reusable classes. Every panel and button in the app uses them.

**Checkpoint:** refresh. You should see a dark navy page with a soft blue glow in the top-right corner.

## Phase 2: Header and tab navigation

At the end of this phase you have a logo, an XP bar and five working tabs, each with its own link.

### Step 3: Build the header and XP bar

HTML, inside `.wrap`:

```html
<header>
  <div class="logo">Byte<span>Sized</span>_
    <small>Fun facts & fundamentals: tech, cyber and networking</small>
  </div>
  <div class="xp">
    <div class="xp-top"><span id="level">Packet Rookie</span><b id="xpText">0 XP</b></div>
    <div class="bar"><div id="xpBar"></div></div>
  </div>
</header>
```

CSS:

```css
header { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
.logo { font-family: var(--mono); font-weight: 600; font-size: 1.35rem; }
.logo span { color: var(--accent); }
.logo small { display: block; font-family: Inter; font-weight: 400; font-size: .8rem; color: var(--muted); }
.xp { min-width: 220px; background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); padding: 10px 14px; }
.xp-top { display: flex; justify-content: space-between; font-size: .82rem; }
.xp-top b { color: var(--accent); }
.bar { height: 8px; background: var(--panel-2); border-radius: 99px; margin-top: 6px; overflow: hidden; }
.bar > div { height: 100%; width: 0; background: linear-gradient(90deg, var(--accent-2), var(--accent)); transition: width .4s; }
```

**Why it works:**

- `display: flex` with `justify-content: space-between` pushes the logo left and the XP box right. `flex-wrap: wrap` stacks them on narrow phones.
- The XP bar is two divs: an outer track (`.bar`) and an inner fill. Later, JavaScript sets the fill's `width` to a percentage, and `transition: width .4s` animates it smoothly.
- Elements that JavaScript needs to change get an `id` (`level`, `xpText`, `xpBar`).

### Step 4: Add tabs with hash routing

HTML, after `</header>`:

```html
<nav id="tabs">
  <button data-tab="facts">⚡ Fun Facts</button>
  <button data-tab="learn">📚 Learn</button>
  <button data-tab="journey">🛰️ Packet Journey</button>
  <button data-tab="binary">🔢 Binary Game</button>
  <button data-tab="quiz">🧠 Quiz</button>
</nav>

<section id="facts"><h2>Fun Facts</h2></section>
<section id="learn"><h2>Fundamentals</h2></section>
<section id="journey"><h2>Packet Journey</h2></section>
<section id="binary"><h2>Binary Game</h2></section>
<section id="quiz"><h2>Quiz</h2></section>
```

CSS:

```css
nav { display: flex; gap: 6px; margin: 22px 0 18px; overflow-x: auto; padding-bottom: 4px; }
nav button { background: transparent; border: 1px solid var(--line); border-radius: 99px; padding: 8px 16px; white-space: nowrap; color: var(--muted); transition: .2s; }
nav button:hover { color: var(--text); border-color: var(--accent-2); }
nav button.active { background: var(--accent); color: #05221b; border-color: var(--accent); font-weight: 600; }
section { display: none; animation: fade .3s; }
section.active { display: block; }
@keyframes fade { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
.sub { color: var(--muted); margin: 0 0 18px; }
```

JavaScript, inside `<script>`:

```js
const TAB_IDS = ["facts", "learn", "journey", "binary", "quiz"];

function showTab(id) {
  if (!TAB_IDS.includes(id)) id = "facts";          // unknown or empty hash: go home
  document.querySelectorAll("section").forEach(s =>
    s.classList.toggle("active", s.id === id));
  document.querySelectorAll("#tabs button").forEach(b =>
    b.classList.toggle("active", b.dataset.tab === id));
}

document.getElementById("tabs").addEventListener("click", e => {
  const btn = e.target.closest("button");
  if (btn) location.hash = btn.dataset.tab;
});
window.addEventListener("hashchange", () => showTab(location.hash.slice(1)));
showTab(location.hash.slice(1));
```

**Why it works:**

- **Show one, hide the rest:** all sections are hidden by default. Adding the class `active` shows one. `classList.toggle("active", condition)` adds the class when the condition is true and removes it when it's false.
- **`data-tab`** stores custom data on an element. You read it in JavaScript with `btn.dataset.tab`.
- **Event delegation:** instead of one listener per button, there's one listener on `<nav>`. `e.target.closest("button")` finds the button you clicked, even if you clicked the emoji inside it.
- **Hash routing:** clicking sets the URL to `...#quiz`. The `hashchange` event then calls `showTab`. This gives every tab its own shareable link, and the browser's Back button works for free.
- `location.hash.slice(1)` removes the `#`, so `"#quiz"` becomes `"quiz"`.

**Checkpoint:** clicking each tab shows its heading and highlights the button, and the URL changes.

## Phase 3: The data layer

All of the app's content lives in six arrays at the top of the script, kept separate from the code that displays it. This is the most important design decision in the project: adding a fact or a question means adding one line, and you never touch the logic.

### Step 5: Define the data arrays

Put these at the **top** of `<script>`, above the tab code. Start with two or three items in each, and add more once everything works. The live app has 30 facts, 9 lessons and 20 questions.

```js
// Fun facts: one object per fact
const FACTS = [
  { cat: "Networking", emoji: "💬", text: "The first message sent over ARPANET (1969) was meant to be \"LOGIN\". The system crashed after \"LO\"." },
  { cat: "Tech",       emoji: "🦋", text: "In 1947, engineers found a real moth stuck in the Harvard Mark II, the 'first actual case of bug being found'." },
  { cat: "Cyber",      emoji: "📅", text: "A zero-day is a flaw the vendor has known about for zero days, so there's no fix yet." },
];

// Lessons: body is an HTML string shown when the card is opened
const LESSONS = [
  { id: "osi", icon: "🧱", title: "The OSI Model", summary: "7 layers that explain how data moves.",
    body: `<p>Click a layer:</p>
           <div class="osi" id="osiStack"></div>
           <div class="osi-info" id="osiInfo">Select a layer above.</div>
           <div class="tip">Memory trick (1 to 7): Please Do Not Throw Sausage Pizza Away.</div>` },
  { id: "ports", icon: "🚪", title: "Ports & Protocols", summary: "If an IP is a building, a port is the apartment number.",
    body: `<table><tr><th>Port</th><th>Protocol</th><th>Used for</th></tr>
           <tr><td>22</td><td>SSH</td><td>Secure remote login</td></tr>
           <tr><td>443</td><td>HTTPS</td><td>Web (encrypted)</td></tr></table>` },
];

// OSI layers, top (7) to bottom (1)
const OSI = [
  { n: 7, name: "Application",  info: "What apps talk through: HTTP, DNS, SMTP, SSH." },
  { n: 6, name: "Presentation", info: "Formats, compresses and encrypts data." },
  { n: 5, name: "Session",      info: "Opens, manages and closes conversations." },
  { n: 4, name: "Transport",    info: "TCP and UDP, plus port numbers." },
  { n: 3, name: "Network",      info: "Routes packets using IP addresses. Routers work here." },
  { n: 2, name: "Data Link",    info: "Frames and MAC addresses. Switches work here." },
  { n: 1, name: "Physical",     info: "Electricity, light and radio waves." },
];

// Packet Journey: the stops, and the steps (at = which stop the packet sits on)
const NODES = [
  { icon: "💻", label: "You" }, { icon: "📶", label: "Router" }, { icon: "📖", label: "DNS" },
  { icon: "🌐", label: "Internet" }, { icon: "🖥️", label: "Server" },
];
const JOURNEY = [
  { at: 0, title: "You type a URL",          text: "You enter example.com and press Enter." },
  { at: 1, title: "Out through your router", text: "NAT swaps your private IP for your public IP." },
  { at: 2, title: "DNS lookup",              text: "A resolver turns example.com into an IP address." },
  { at: 3, title: "Across the internet",     text: "Packets hop router to router. Each hop lowers TTL by 1." },
  { at: 4, title: "TCP handshake",           text: "SYN, SYN-ACK, ACK on port 443." },
  { at: 4, title: "TLS handshake",           text: "Keys agreed, certificate checked, padlock appears." },
  { at: 4, title: "HTTP request",            text: "GET / and the server replies 200 OK with HTML." },
  { at: 0, title: "Page renders",            text: "Your browser draws the page." },
];

// Quiz: a = answers, c = index of the correct answer (0-based), e = explanation
const QUIZ = [
  { q: "Which port does HTTPS use by default?", a: ["80", "443", "22", "53"], c: 1, e: "HTTPS uses 443. Plain HTTP uses 80." },
  { q: "What does DNS do?", a: ["Encrypts traffic", "Translates names to IPs", "Assigns MACs", "Blocks malware"], c: 1, e: "DNS is the internet's phone book." },
  { q: "How many bits are in an IPv4 address?", a: ["16", "32", "64", "128"], c: 1, e: "4 octets x 8 bits = 32." },
];

// Levels: the XP needed to reach each one
const LEVELS = [
  { xp: 0, name: "Packet Rookie" }, { xp: 50, name: "Port Scout" }, { xp: 150, name: "Router Ranger" },
  { xp: 300, name: "Firewall Guardian" }, { xp: 500, name: "Network Ninja" }, { xp: 800, name: "Cyber Legend" },
];
```

**Why it works:**

- An **array of objects** is a list of records. Every item has the same keys, so one function can display any of them. In Python this is a list of dictionaries.
- `const` means the variable name can't be reassigned. You can still add items to the array.
- **Backticks** (`` ` ``) make a template literal, which can span several lines. That's why lesson bodies use them.
- In `QUIZ`, `c` counts from 0, so `c: 1` means the second answer. Off-by-one mistakes here are the most common quiz bug.
- `\"` puts a quote mark inside a string that's already wrapped in quotes.

**Tip:** fact-check every fact you add. Myths spread easily in tech. For example, the story that error 404 was named after "Room 404 at CERN" is false, so the app lists it as a busted myth.

## Phase 4: Build the features

Each step fills in one tab. Replace the placeholder `<section>` from Step 4 with the fuller HTML shown. Every step leaves you with a feature that works.

You'll see `addXP(...)` calls in this phase. That function is written in Step 11, so add this temporary stand-in near the top of your script for now, and delete it in Step 11:

```js
function addXP() {}   // temporary: replaced in Step 11
```

### Step 6: Fun Facts

HTML:

```html
<section id="facts">
  <h2>Fun Facts</h2>
  <p class="sub">Tap "Next fact" to get a random one. Each new fact earns 1 XP.</p>
  <div class="chips" id="factFilters"></div>
  <div class="card fact">
    <span class="tag" id="factTag"></span>
    <span class="count" id="factCount"></span>
    <div class="emoji" id="factEmoji"></div>
    <p id="factText"></p>
  </div>
  <div class="row">
    <button class="btn" id="nextFact">Next fact →</button>
    <button class="btn ghost" id="copyFact">Copy fact</button>
  </div>
</section>
```

CSS:

```css
.chips { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 14px; }
.chip { background: var(--panel); border: 1px solid var(--line); border-radius: 99px; padding: 5px 12px; font-size: .85rem; color: var(--muted); }
.chip.active { color: var(--text); border-color: var(--accent); }
.fact { min-height: 210px; display: flex; flex-direction: column; justify-content: center; text-align: center; position: relative; }
.fact .emoji { font-size: 2.6rem; }
.fact .tag { position: absolute; top: 14px; left: 16px; font-family: var(--mono); font-size: .72rem; color: var(--accent); text-transform: uppercase; letter-spacing: 1px; }
.fact .count { position: absolute; top: 14px; right: 16px; font-size: .75rem; color: var(--muted); }
.fact p { font-size: 1.12rem; max-width: 640px; margin: 12px auto 0; }
.row { display: flex; gap: 10px; justify-content: center; margin-top: 16px; flex-wrap: wrap; }
```

JavaScript:

```js
let factFilter = "All";
let currentFact = null;
const seenFacts = new Set();

function renderFilters() {
  const cats = ["All", ...new Set(FACTS.map(f => f.cat))];
  document.getElementById("factFilters").innerHTML = cats.map(c =>
    `<button class="chip ${c === factFilter ? "active" : ""}" data-cat="${c}">${c}</button>`).join("");
}
document.getElementById("factFilters").addEventListener("click", e => {
  const b = e.target.closest("button");
  if (!b) return;
  factFilter = b.dataset.cat;
  renderFilters();
  nextFact();
});

function nextFact() {
  const pool = FACTS.filter(f => factFilter === "All" || f.cat === factFilter);
  let pick;
  do { pick = pool[Math.floor(Math.random() * pool.length)]; }
  while (pool.length > 1 && pick === currentFact);
  currentFact = pick;
  document.getElementById("factEmoji").textContent = pick.emoji;
  document.getElementById("factText").textContent = pick.text;
  document.getElementById("factTag").textContent = pick.cat;
  if (!seenFacts.has(pick)) { seenFacts.add(pick); if (seenFacts.size > 1) addXP(1); }
  document.getElementById("factCount").textContent = `${seenFacts.size}/${FACTS.length} seen`;
}
document.getElementById("nextFact").addEventListener("click", nextFact);

document.getElementById("copyFact").addEventListener("click", async () => {
  try { await navigator.clipboard.writeText(currentFact.text); toast("Copied!"); }
  catch { toast("Couldn't copy here"); }
});
```

**Why it works:**

- **Unique categories:** `FACTS.map(f => f.cat)` gives every category, repeats included. `new Set(...)` removes the duplicates, and `...` (spread) unpacks the Set back into an array after "All".
- **Random pick:** `Math.random()` returns a number from 0 up to (not including) 1. Multiplying by the length and rounding down with `Math.floor` gives a valid index.
- **No repeats in a row:** the `do...while` loop picks again if it landed on the current fact. The `pool.length > 1` check stops an infinite loop when a category has only one fact.
- **`filter`** keeps the items for which the test returns true.
- **`textContent` vs `innerHTML`:** `textContent` shows text exactly as written and never runs it as HTML. Use it for anything that is plain text. It's safer and faster.
- **XP:** a `Set` remembers which facts have been seen, so you only earn XP for new ones. The first fact appears automatically on load, so it's free.
- **`toast()`** is the small pop-up message built in Step 11. Until then, the Copy button shows an error in the console, which is expected.

### Step 7: Learn cards and the OSI stack

HTML:

```html
<section id="learn">
  <h2>Fundamentals</h2>
  <p class="sub">Short lessons on the core ideas. Open each one to earn XP.</p>
  <div class="grid" id="lessonGrid"></div>
  <div class="card detail" id="lessonDetail" style="display:none; margin-top:14px"></div>
</section>
```

CSS:

```css
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 12px; }
.lesson { text-align: left; background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); padding: 16px; transition: .2s; }
.lesson:hover { border-color: var(--accent-2); transform: translateY(-2px); }
.lesson h3 { margin: 6px 0 4px; font-size: 1rem; }
.lesson p { margin: 0; color: var(--muted); font-size: .88rem; }
.lesson.done { border-color: #2b6b5d; }
.lesson.done h3::after { content: " ✓"; color: var(--accent); }
.detail table { width: 100%; border-collapse: collapse; font-size: .9rem; margin: 10px 0; }
.detail th, .detail td { text-align: left; padding: 7px 8px; border-bottom: 1px solid var(--line); }
.tip { border-left: 3px solid var(--warn); background: #2a2413; padding: 10px 14px; border-radius: 6px; margin-top: 12px; }
.osi { display: grid; gap: 5px; margin: 12px 0; }
.osi button { display: flex; gap: 12px; text-align: left; border: 1px solid var(--line); background: var(--panel-2); border-radius: 9px; padding: 9px 12px; }
.osi button .n { font-family: var(--mono); color: var(--accent); width: 20px; }
.osi button.sel { border-color: var(--accent); background: #13352f; }
.osi-info { min-height: 70px; background: var(--panel-2); border-radius: 9px; padding: 12px 14px; }
```

JavaScript:

```js
const doneLessons = new Set();   // Step 11 makes this remember between visits

function renderLessons() {
  document.getElementById("lessonGrid").innerHTML = LESSONS.map(l => `
    <button class="lesson ${doneLessons.has(l.id) ? "done" : ""}" data-id="${l.id}">
      <div>${l.icon}</div><h3>${l.title}</h3><p>${l.summary}</p>
    </button>`).join("");
}

document.getElementById("lessonGrid").addEventListener("click", e => {
  const b = e.target.closest(".lesson");
  if (!b) return;
  const lesson = LESSONS.find(l => l.id === b.dataset.id);
  const box = document.getElementById("lessonDetail");
  box.style.display = "block";
  box.innerHTML = `<h3>${lesson.icon} ${lesson.title}</h3>${lesson.body}`;
  if (lesson.id === "osi") renderOSI();
  box.scrollIntoView({ behavior: "smooth", block: "start" });
  if (!doneLessons.has(lesson.id)) {
    doneLessons.add(lesson.id);
    addXP(5, "lesson opened");
    renderLessons();
  }
});

function renderOSI() {
  const stack = document.getElementById("osiStack");
  stack.innerHTML = OSI.map(l =>
    `<button data-n="${l.n}"><span class="n">${l.n}</span>${l.name}</button>`).join("");
  stack.addEventListener("click", e => {
    const b = e.target.closest("button");
    if (!b) return;
    stack.querySelectorAll("button").forEach(x => x.classList.toggle("sel", x === b));
    const layer = OSI.find(l => l.n == b.dataset.n);
    document.getElementById("osiInfo").innerHTML = `<b>Layer ${layer.n}: ${layer.name}</b><br>${layer.info}`;
  });
}
```

**Why it works:**

- **`map().join("")`** is the core rendering trick. `map` turns each lesson object into an HTML string, and `join("")` glues the strings together with nothing between them. It's like a Python list comprehension followed by `"".join(...)`.
- **Responsive grid with no media queries:** `repeat(auto-fill, minmax(260px, 1fr))` fits as many 260px-wide columns as the screen allows, then stretches them to fill the row.
- **`find`** returns the first item that matches, so you look up the clicked lesson by its `id`.
- **Elements made on the fly:** `#osiStack` doesn't exist until the OSI lesson's HTML is inserted, which is why `renderOSI()` runs right after `innerHTML` is set.
- `l.n == b.dataset.n` uses `==` on purpose: `dataset` values are always text ("3") while `n` is a number (3). A stricter way is `l.n === +b.dataset.n`.
- **`h3::after`** adds a check mark with CSS alone. No extra HTML is needed.

### Step 8: Packet Journey animation

HTML:

```html
<section id="journey">
  <h2>What happens when you visit a website?</h2>
  <p class="sub">Follow your request from the keyboard to the server and back.</p>
  <div class="card">
    <div class="track" id="track"><span class="packet" id="packet">📦</span></div>
    <div class="step-title" id="stepNum"></div>
    <h3 id="stepTitle"></h3>
    <p id="stepText"></p>
    <div class="row" style="justify-content:space-between">
      <button class="btn ghost" id="prevStep">← Back</button>
      <button class="btn" id="nextStep">Next →</button>
    </div>
  </div>
</section>
```

CSS:

```css
.track { display: flex; justify-content: space-between; align-items: center; position: relative; margin: 26px 6px 18px; }
.track::before { content: ""; position: absolute; left: 20px; right: 20px; top: 50%; height: 2px; background: var(--line); }
.node { position: relative; z-index: 1; text-align: center; font-size: .75rem; color: var(--muted); width: 70px; }
.node .dot { width: 46px; height: 46px; margin: 0 auto 6px; border-radius: 50%; background: var(--panel-2); border: 2px solid var(--line); display: grid; place-items: center; font-size: 1.3rem; transition: .3s; }
.node.on .dot { border-color: var(--accent); box-shadow: 0 0 18px #3ee6c155; }
.node.on { color: var(--text); }
.packet { position: absolute; top: -30px; left: 0; font-size: 1.1rem; transition: left .7s ease; z-index: 2; }
.step-title { font-family: var(--mono); color: var(--accent); font-size: .8rem; text-transform: uppercase; letter-spacing: 1px; }
```

JavaScript:

```js
let step = 0;
const track = document.getElementById("track");
track.insertAdjacentHTML("beforeend", NODES.map((n, i) =>
  `<div class="node" data-i="${i}"><div class="dot">${n.icon}</div>${n.label}</div>`).join(""));

function renderStep() {
  const s = JOURNEY[step];
  document.getElementById("stepNum").textContent = `Step ${step + 1} of ${JOURNEY.length}`;
  document.getElementById("stepTitle").textContent = s.title;
  document.getElementById("stepText").textContent = s.text;
  document.querySelectorAll(".node").forEach(n => n.classList.toggle("on", +n.dataset.i === s.at));
  const node = track.querySelector(`.node[data-i="${s.at}"]`);
  document.getElementById("packet").style.left = (node.offsetLeft + node.offsetWidth / 2 - 10) + "px";
  document.getElementById("prevStep").disabled = step === 0;
  document.getElementById("nextStep").textContent = step === JOURNEY.length - 1 ? "Start over ↺" : "Next →";
}
document.getElementById("nextStep").addEventListener("click", () => {
  if (step === JOURNEY.length - 1) { step = 0; addXP(10, "journey complete"); }
  else step++;
  renderStep();
});
document.getElementById("prevStep").addEventListener("click", () => {
  if (step > 0) { step--; renderStep(); }
});
```

Then add one line to the end of `showTab()` from Step 4:

```js
  if (id === "journey") renderStep();
```

**Why it works:**

- **The line behind the icons** is a `::before` pseudo-element: an empty, 2px-tall box stretched across the track. `z-index` keeps the icons above it.
- **Moving the packet:** `offsetLeft` is a node's distance from the left of the track. Adding half its width finds its center. Setting `style.left` moves the packet, and `transition: left .7s` turns the jump into a glide.
- **`+n.dataset.i`:** the `+` turns the text "2" into the number 2, so `===` can compare it with `s.at`.
- **Ternary operator:** `condition ? a : b` is a one-line if/else. It switches the button label on the last step.
- **The bug this avoids:** a hidden tab has zero width, so `offsetLeft` is 0 and the packet gets stuck on the left. Calling `renderStep()` when the Journey tab opens measures the positions once they're visible. Look for this kind of bug whenever you measure elements.

### Step 9: Binary Game

**Version 2 note:** the bit-flipping game becomes "Practice mode" inside the Converter tab in Phase 7. Build it here first: the same code moves there unchanged.

HTML:

```html
<section id="binary">
  <h2>Binary Game</h2>
  <p class="sub">Every IPv4 address is 4 numbers from 0 to 255, each stored as 8 bits. Turn bits on to build the target.</p>
  <div class="card">
    <div class="target" id="target">0</div>
    <div class="bits" id="bits"></div>
    <div class="status" id="binStatus"></div>
    <div class="row">
      <button class="btn ghost" id="hint">Hint</button>
      <button class="btn" id="newTarget">New number</button>
    </div>
    <p class="sub" style="text-align:center;margin:14px 0 0">Streak: <b id="streak">0</b></p>
  </div>
</section>
```

CSS:

```css
.target { font-family: var(--mono); font-size: 3rem; text-align: center; color: var(--accent); }
.bits { display: grid; grid-template-columns: repeat(8, 1fr); gap: 6px; margin: 16px 0; }
.bit { border: 1px solid var(--line); background: var(--panel-2); border-radius: 10px; padding: 10px 0; text-align: center; }
.bit .v { font-family: var(--mono); font-size: 1.6rem; display: block; }
.bit .w { font-size: .72rem; color: var(--muted); }
.bit.on { background: #13352f; border-color: var(--accent); }
.bit.on .v { color: var(--accent); }
.status { text-align: center; font-family: var(--mono); min-height: 24px; }
```

JavaScript:

```js
const WEIGHTS = [128, 64, 32, 16, 8, 4, 2, 1];
let bits = [0, 0, 0, 0, 0, 0, 0, 0];
let target = 0, streak = 0, solved = false;

function newTarget() {
  target = Math.floor(Math.random() * 256);
  bits = bits.map(() => 0);
  solved = false;
  document.getElementById("target").textContent = target;
  document.getElementById("binStatus").textContent = "";
  renderBits();
}

function renderBits() {
  document.getElementById("bits").innerHTML = WEIGHTS.map((w, i) =>
    `<button class="bit ${bits[i] ? "on" : ""}" data-i="${i}"><span class="v">${bits[i]}</span><span class="w">${w}</span></button>`).join("");
  const value = bits.reduce((sum, b, i) => sum + b * WEIGHTS[i], 0);
  const status = document.getElementById("binStatus");
  if (value === target && !solved) {
    solved = true; streak++;
    status.textContent = `✔ ${bits.join("")} = ${target}. Nice!`;
    addXP(15, "binary solved");
  } else if (!solved) {
    status.textContent = `Current: ${value}`;
  }
  document.getElementById("streak").textContent = streak;
}

document.getElementById("bits").addEventListener("click", e => {
  const b = e.target.closest(".bit");
  if (!b || solved) return;
  bits[b.dataset.i] ^= 1;
  renderBits();
});
document.getElementById("newTarget").addEventListener("click", () => {
  if (!solved) streak = 0;
  newTarget();
});
document.getElementById("hint").addEventListener("click", () => {
  const big = WEIGHTS.find(w => w <= target);
  document.getElementById("binStatus").textContent = target === 0
    ? "Hint: 0 means every bit is off!"
    : `Hint: the biggest bit that fits in ${target} is ${big}. Subtract it and repeat.`;
});
```

**Why it works:**

- **Binary in one line:** each bit is worth its weight when it's on. `reduce` walks the array and keeps a running total: `sum + bit x weight`. For 00100011, that's 32 + 2 + 1 = 35.
- **`^= 1` (XOR):** flips 0 to 1 and 1 to 0. It's the shortest way to write a toggle.
- **`Math.random() * 256`** gives 0 to 255, exactly the range of one IPv4 octet. That's the networking lesson hidden inside the game.
- **The hint** uses the greedy method people use to convert by hand: take the biggest weight that fits, subtract it, and repeat.
- **The `solved` flag** locks the board after a win, so you can't earn XP twice for the same number.

### Step 10: Quiz engine

HTML:

```html
<section id="quiz">
  <h2>Quiz</h2>
  <p class="sub">10 random questions per round. 10 XP for each right answer.</p>
  <div class="card" id="quizBox"></div>
</section>
```

CSS:

```css
.q-meta { display: flex; justify-content: space-between; color: var(--muted); font-size: .85rem; margin-bottom: 8px; }
.q { font-size: 1.15rem; font-weight: 600; margin: 4px 0 14px; }
.opts { display: grid; gap: 8px; }
.opt { text-align: left; background: var(--panel-2); border: 1px solid var(--line); border-radius: 10px; padding: 12px 14px; }
.opt:hover:not(:disabled) { border-color: var(--accent-2); }
.opt.right { border-color: var(--accent); background: #13352f; }
.opt.wrong { border-color: var(--bad); background: #3a1820; }
.explain { margin-top: 12px; color: var(--muted); }
```

JavaScript:

```js
let round = [], qi = 0, score = 0;

function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function startQuiz() {
  round = shuffle(QUIZ).slice(0, 10);
  qi = 0; score = 0;
  renderQuestion();
}

function renderQuestion() {
  const box = document.getElementById("quizBox");
  if (qi === round.length) {
    box.innerHTML = `<div style="text-align:center">
      <h3>You scored ${score} / ${round.length}</h3>
      <button class="btn" id="again">Play again</button></div>`;
    document.getElementById("again").onclick = startQuiz;
    return;
  }
  const q = round[qi];
  box.innerHTML = `
    <div class="q-meta"><span>Question ${qi + 1}/${round.length}</span><span>Score: ${score}</span></div>
    <div class="q">${q.q}</div>
    <div class="opts">${q.a.map((opt, i) => `<button class="opt" data-i="${i}">${opt}</button>`).join("")}</div>
    <div class="explain" id="explain"></div>`;

  box.querySelector(".opts").addEventListener("click", e => {
    const b = e.target.closest(".opt");
    if (!b) return;
    const picked = +b.dataset.i;
    box.querySelectorAll(".opt").forEach((o, i) => {
      o.disabled = true;
      if (i === q.c) o.classList.add("right");
      else if (i === picked) o.classList.add("wrong");
    });
    if (picked === q.c) { score++; addXP(10, "correct"); }
    document.getElementById("explain").innerHTML =
      `${picked === q.c ? "✅ Correct!" : "❌ Not quite."} ${q.e}
       <div class="row" style="justify-content:flex-end"><button class="btn" id="nextQ">Next →</button></div>`;
    document.getElementById("nextQ").onclick = () => { qi++; renderQuestion(); };
  });
}
```

**Why it works:**

- **Fisher-Yates shuffle:** walk backward through the array and swap each item with a random one at or before it. Every order is equally likely. The popular shortcut `arr.sort(() => Math.random() - 0.5)` is biased, so avoid it.
- `[...arr]` copies the array first, so the original `QUIZ` order is never changed.
- `[a[i], a[j]] = [a[j], a[i]]` swaps two values in one line, like Python's `a, b = b, a`.
- **`slice(0, 10)`** takes the first 10. If you have fewer than 10 questions, it takes them all.
- **A tiny state machine:** the quiz is either "showing question `qi`" or "finished" (when `qi === round.length`). `renderQuestion()` checks which state it's in and draws that screen.
- **Locking answers:** setting `disabled = true` on every option stops double-clicks from counting twice.
- **Always show the explanation**, right or wrong. That's where the learning happens.

**Checkpoint:** all five tabs now work. The XP bar doesn't move yet. That's Phase 5.

## Phase 5: XP, levels and startup

This phase brings the app to life: actions earn points, the bar fills, levels change, and progress survives a page refresh.

### Step 11: XP, levels, saving and toasts

First, **delete** the temporary `function addXP() {}` from Phase 4. Then add this HTML just before `<script>`:

```html
<div class="toast" id="toast"></div>
```

CSS:

```css
.toast { position: fixed; bottom: 22px; left: 50%; transform: translateX(-50%) translateY(80px); background: var(--accent); color: #05221b; font-weight: 600; padding: 9px 18px; border-radius: 99px; transition: .3s; pointer-events: none; }
.toast.show { transform: translateX(-50%) translateY(0); }
```

JavaScript, placed right after the data arrays:

```js
function load(key, fallback) {
  try { return JSON.parse(localStorage.getItem(key)) ?? fallback; }
  catch { return fallback; }
}
function save(key, value) {
  try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* storage blocked: fine */ }
}

let xp = load("bs_xp", 0);

function addXP(amount, msg) {
  xp += amount;
  save("bs_xp", xp);
  renderXP();
  toast(`+${amount} XP${msg ? " · " + msg : ""}`);
}

function renderXP() {
  let i = LEVELS.length - 1;
  while (xp < LEVELS[i].xp) i--;
  const cur = LEVELS[i], next = LEVELS[i + 1];
  document.getElementById("level").textContent = cur.name;
  document.getElementById("xpText").textContent = `${xp} XP`;
  const pct = next ? ((xp - cur.xp) / (next.xp - cur.xp)) * 100 : 100;
  document.getElementById("xpBar").style.width = pct + "%";
}

let toastTimer;
function toast(text) {
  const t = document.getElementById("toast");
  t.textContent = text;
  t.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove("show"), 1400);
}
```

Last, make finished lessons persist. In Step 7, change the `doneLessons` line to:

```js
const doneLessons = new Set(load("bs_lessons", []));
```

and inside the lesson click handler, after `doneLessons.add(lesson.id);`, add:

```js
save("bs_lessons", [...doneLessons]);
```

**Why it works:**

- **`localStorage`** is a small key-value store built into the browser. It survives refreshes and restarts, but only on that one browser and device.
- It stores **text only**. `JSON.stringify` turns numbers, arrays and objects into text, and `JSON.parse` turns them back. A `Set` can't be stored directly, so it's spread into an array first (`[...doneLessons]`).
- **`try/catch`** matters because some browsers block storage (private mode, strict settings). Without it, the whole app would crash. With it, the app still works and just forgets progress.
- **`??` (nullish coalescing)** returns the fallback when nothing is saved yet (`null`).
- **Finding the level:** start at the top level and step down until your XP is high enough. The bar's percentage is your progress between the current level and the next one. At the top level there's no "next", so the bar shows 100%.
- **The toast** sits 80px below the screen. Adding `.show` slides it up, and `setTimeout` removes the class after 1.4 seconds. `clearTimeout` restarts the timer if XP arrives quickly, so toasts don't flicker.

### Step 12: Start the app

At the very end of `<script>`, replace the single `showTab(...)` line from Step 4 with this startup block:

```js
renderXP();
renderFilters();
nextFact();
renderLessons();
newTarget();
startQuiz();
showTab(location.hash.slice(1));
renderStep();
window.addEventListener("resize", renderStep);
```

**Why it works:**

- Function **declarations** (`function name() {}`) can be called from anywhere in the script. Variables declared with `let` and `const` can't be used before their line. Running everything from one block at the bottom means every variable and function is ready first.
- This startup list is also your table of contents: reading it tells you everything the app does on load.
- The `resize` listener re-centers the packet when the window size changes.

**Checkpoint:** earn some XP, refresh the page, and check that your XP and finished lessons are still there.

## Phase 6: Polish, test, debug and publish

The app works. This phase makes it feel finished and gets it online.

### Step 13: Polish for phones

Add at the end of your CSS:

```css
@media (max-width: 560px) {
  .node { width: 50px; font-size: .65rem; }
  .node .dot { width: 36px; height: 36px; font-size: 1rem; }
  .bit .v { font-size: 1.2rem; }
  .target { font-size: 2.3rem; }
}
```

**Why it works:** a media query applies its rules only when the condition is true, here on screens 560px wide or less. That's where five journey icons and eight bits would otherwise squeeze together. Other small touches already in the app: hover lifts on cards, the fade-in on each tab, and disabled buttons dimmed to 40% opacity.

### Step 14: Test and debug

Work through this checklist:

- [ ] Every tab opens, and its URL (`#quiz` and so on) reloads to the same tab.
- [ ] The category filters show only matching facts.
- [ ] Every OSI layer shows its info.
- [ ] The packet sits over the correct icon at all 8 steps, including after resizing the window.
- [ ] The binary game: solving gives XP once, skipping resets the streak, and 0 and 255 both work.
- [ ] The quiz: the correct answer always turns green, the score adds up, and Play again reshuffles.
- [ ] XP and finished lessons survive a refresh.
- [ ] It looks right in your browser's phone view (F12, then the device icon).

Debugging tools:

| Tool | How to open | Use it for |
| --- | --- | --- |
| Console | F12, Console tab | Red error messages with the line number |
| `console.log(x)` | Type it into your code | Printing a variable's value at that moment |
| Elements panel | F12, Elements tab | Checking that classes like `active` were added |
| Application panel | F12, Application, Local Storage | Viewing or clearing saved XP (`bs_xp`) |

Common bugs and their fixes:

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `Cannot read properties of null` | An `id` in JavaScript doesn't match the HTML | Check spelling: `getElementById` is case-sensitive |
| `X is not defined` | Function or variable used before it exists, or a typo | Check the name; keep startup calls at the bottom |
| Quiz marks the wrong answer correct | `c` index off by one | Remember `c` counts from 0 |
| Packet stuck on the left | Measured while the tab was hidden | Call `renderStep()` in `showTab` (Step 8) |
| Nothing happens on click | Listener on the wrong element, or `closest()` selector wrong | `console.log(e.target)` inside the listener |

### Step 15: Publish it

You have three options:

1. **Claude artifact:** ask Claude to publish the file. You get a private link to share when you choose. This is how the live version was published.
2. **GitHub Pages (free, permanent):** push the folder to a GitHub repo, then go to Settings > Pages and choose the `main` branch. Your site appears at `https://<username>.github.io/<repo>/`. This is good practice for Recruiter Hub.
3. **Netlify Drop:** drag the folder onto [app.netlify.com/drop](https://app.netlify.com/drop) for an instant link.

## Phase 7: Converter and subnet calculator

Version 2 starts here. Phases 7–12 each add one tab or area. They reuse the same data → state → render → event pattern, so the guide now shows the **key code** for each feature rather than every line. The complete code is in `index.html` in the GitHub repo (Phase 13).

Rename the Binary Game tab to Converter: change its button to `data-tab="converter"`, update `TAB_IDS`, and keep old links working with one line at the top of `showTab()`:

```js
if (id === "binary") id = "converter";   // old #binary links still work
```

### Step 16: Live number converter

Four inputs (decimal, binary, hex, octal). Typing in any one updates the others.

```js
const BASES = [
  { id: "cDec", base: 10, re: /^[0-9]+$/ },
  { id: "cBin", base: 2,  re: /^[01]+$/ },
  { id: "cHex", base: 16, re: /^[0-9a-f]+$/i },
  { id: "cOct", base: 8,  re: /^[0-7]+$/ },
];

function convertFrom(sourceId) {
  const src = BASES.find(b => b.id === sourceId);
  const raw = document.getElementById(sourceId).value.trim();
  if (!src.re.test(raw)) return showError(`That isn't valid base ${src.base}.`);
  const n = parseInt(raw, src.base);                 // text in base X -> number
  if (n > 4294967295) return showError("Too big: the limit is 32 bits.");
  BASES.forEach(b => {
    if (b.id !== sourceId) document.getElementById(b.id).value = n.toString(b.base).toUpperCase();
  });
}
BASES.forEach(b => document.getElementById(b.id).addEventListener("input", () => convertFrom(b.id)));
```

**Why it works:**

- `parseInt(text, base)` reads text in any base, and `number.toString(base)` writes it back out. Those two calls are the whole converter.
- **Validate before you convert.** `parseInt("102", 2)` quietly returns 2, because it stops at the first bad digit. The regex catches this and shows a clear error instead of a wrong answer.
- The `input` event fires on every keystroke, so the conversion feels live.

### Step 17: IPv4 subnet calculator

The user types `192.168.1.10/24` and sees the mask, network, broadcast, host range and address type, each in binary too.

```js
const ip   = ((o[0] << 24) | (o[1] << 16) | (o[2] << 8) | o[3]) >>> 0;   // 4 octets -> one 32-bit number
const mask = prefix === 0 ? 0 : (0xFFFFFFFF << (32 - prefix)) >>> 0;
const network   = (ip & mask) >>> 0;              // keep the network bits
const broadcast = (network | (~mask >>> 0)) >>> 0; // turn every host bit on
const usable    = prefix >= 31 ? 2 ** (32 - prefix) : 2 ** (32 - prefix) - 2;
const ipToStr = n => [24, 16, 8, 0].map(s => (n >>> s) & 255).join(".");
```

**Why it works:**

- An IPv4 address really is one 32-bit number. Shifting each octet into place (`<< 24`, `<< 16` and so on) builds it.
- **AND with the mask** keeps only the network part. **OR with the inverted mask** sets all host bits to 1, which is the broadcast address. This is exactly the math you do by hand for Network+.
- `>>> 0` matters: JavaScript's bitwise operators return *signed* 32-bit numbers, so 192.x.x.x would come out negative. `>>> 0` converts the result back to unsigned.
- /31 and /32 are special cases with no broadcast address, so the code handles them separately.

Finally, move the Step 9 binary game inside a `<details>` element under the calculator as **Practice mode**. People use converters at work, but reading binary by eye is still tested on exams.

## Phase 8: The Arcade

The Arcade turns facts you need to memorize (ports, acronyms, OSI layers, subnetting) into short timed games. You build seven games, all following one pattern.

### Step 18: A game switcher you can reuse

One row of chips and one panel per game. Only the panel with class `active` shows. The Labs tab (Phase 10) reuses the same pattern.

```html
<div class="chips" id="arcadeMenu">
  <button class="chip active" data-game="flash">🃏 Flashcards</button>
  <button class="chip" data-game="ports">🔌 Port Match</button>
</div>
<div class="card game active" id="g-flash">...</div>
<div class="card game" id="g-ports">...</div>
```

```js
document.getElementById("arcadeMenu").addEventListener("click", e => {
  const b = e.target.closest("button");
  if (!b) return;
  document.querySelectorAll("#arcadeMenu .chip").forEach(c => c.classList.toggle("active", c === b));
  document.querySelectorAll(".game").forEach(g => g.classList.toggle("active", g.id === "g-" + b.dataset.game));
});
```

**Why it works:** it's the tab pattern from Step 4 again, nested one level down. Naming each panel `g-` + the button's `data-game` value links the two without any lookup table.

### Step 19: Flashcards with spaced repetition

Each card lives in a "box": 1 = learning, 2 = reviewing, 3 = mastered. Cards in box 1 come up six times as often as cards in box 3. This is the **Leitner system**, a simple form of spaced repetition.

```js
let cardBoxes = load("bs_cards", {});          // card front -> box 1, 2 or 3
const boxOf = c => cardBoxes[c.f] || 1;
const weight = { 1: 6, 2: 3, 3: 1 };

// weighted random pick: subtract weights until you go below zero
let r = Math.random() * pool.reduce((s, c) => s + weight[boxOf(c)], 0);
const pick = pool.find(c => (r -= weight[boxOf(c)]) < 0);

function rateCard(gotIt) {
  const before = boxOf(curCard);
  cardBoxes[curCard.f] = gotIt ? Math.min(3, before + 1) : 1;   // miss -> back to box 1
  save("bs_cards", cardBoxes);
  nextCard();
}
```

The flip is pure CSS:

```css
.flash { perspective: 1000px; }
.flash-inner { transition: transform .5s; transform-style: preserve-3d; }
.flash.flipped .flash-inner { transform: rotateY(180deg); }
.face { position: absolute; inset: 0; backface-visibility: hidden; }
.face.back { transform: rotateY(180deg); }
```

**Why it works:**

- **Weighted random:** imagine every card owning a slice of a number line that's as wide as its weight. Pick a random point, then walk the list subtracting weights. The card you're on when you go below zero is the pick.
- Missing a card sends it straight back to box 1, so weak cards keep coming back until you really know them.
- **The flip:** both faces sit on top of each other. `backface-visibility: hidden` hides whichever face points away, and the back face starts pre-rotated 180°, so rotating the container swaps which face you see.
- The rating buttons stay disabled until you flip the card, so you can't skip the act of recalling.

### Step 20: Timed games: Port Match and OSI Stacker

Both games start a timer on the first tap, add a 2-second penalty for each mistake, and save your best time.

```js
const tiles = shuffle(picks.flatMap(p => [
  { key: p.f, label: p.b, kind: "name" },     // "HTTPS"
  { key: p.f, label: p.f, kind: "num" },      // "443"
]));

if (!pm.start) {
  pm.start = Date.now();
  pm.timer = setInterval(() => timeEl.textContent = ((Date.now() - pm.start) / 1000).toFixed(1), 100);
}
// two tiles match when they share a key but are different kinds
if (a.key === c.key && a.kind !== c.kind) { /* matched */ }

// on finish
clearInterval(pm.timer);
const time = Date.now() - pm.start + pm.miss * 2000;
if (!best || time < best) save("bs_pm_best", time);
```

**Why it works:**

- `flatMap` turns each port into *two* tiles in one step. Shuffling them mixes names and numbers.
- **Measure time with `Date.now()`, not by counting intervals.** `setInterval` only redraws the display. Browsers slow intervals down in background tabs, so counting ticks would be wrong.
- Always `clearInterval` when a game ends or restarts. Forgotten timers keep running and stack up.
- The OSI Stacker uses the same idea: it expects layer 7 first, so each correct tap counts `os.next` down from 7 to 0.

### Step 21: Which Layer? and the Terminal Simulator

**Which Layer?** is the quiz engine from Step 10 with the seven OSI layers as the answer buttons and 20 items (switch, TCP, frames and so on) as questions.

The **Terminal Sim** is a command parser. It maps what you type to a function that returns lines of output:

```js
const ALIAS = { ifconfig: "ipconfig", traceroute: "tracert", dig: "nslookup" };
function runCmd(raw) {
  termPrint("C:\\Users\\you> " + raw, "cmd");
  let [name, ...rest] = raw.trim().toLowerCase().split(/\s+/);
  name = ALIAS[name] || name;                          // Mac/Linux names work too
  const fn = TERM[name];
  if (!fn) return termPrint(`'${name}' is not recognized...`, "err");
  fn(rest.join(" ")).forEach(line => termPrint(line));
}
function termPrint(text, cls = "out") {
  const div = document.createElement("div");
  div.className = cls;
  div.textContent = text;          // never innerHTML for typed input
  termOut.appendChild(div);
}
```

**Why it works:**

- **A lookup table beats a long if/else chain.** Adding a command means adding one entry to `TERM`.
- **Security lesson:** whatever the user types is printed with `textContent`, so typing `<img onerror=...>` shows as text and never runs. Inserting user input with `innerHTML` is how cross-site scripting (XSS) bugs happen.
- The input sits inside a `<form>`, so Enter submits it for free. `e.preventDefault()` stops the page from reloading.

### Step 22: Subnet Speed Run and Boss Battle

The **Speed Run** generates endless random subnetting questions from the Step 17 math, with 60 seconds on the clock:

```js
function makeSubnetQ() {
  const kind = ["hosts", "mask", "network", "broadcast"][Math.floor(Math.random() * 4)];
  const prefix = 20 + Math.floor(Math.random() * 11);          // /20 to /30
  // ...build a random 10.x.x.x address, then compute the answer with the Step 17 code
  if (kind === "hosts") return { q: `Usable hosts in a /${prefix}?`, a: String(2 ** (32 - prefix) - 2) };
}
```

The **Boss Battle** reuses the quiz questions, with three twists: the boss has 10 HP (one per correct answer), you have 3 hearts, and each question has a 20-second timer. Running out of time counts as a wrong answer.

**Why it works:** generated questions never run out and can't be memorized by position, so you have to understand the method. Hearts and a timer add just enough pressure to make recall feel like a real exam.

## Phase 9: Cert Prep

Cert Prep is built for students heading into CompTIA exams. It follows the order memory works best in: **understand it** (explain it back), **recall it** (flashcards, drills), then **test it under exam conditions** (timed practice exams).

### Step 23: Model the exams as data

Each exam lists its domains and their official weights. Every question gets a `dom` code that ties it to one domain.

```js
const EXAMS = {
  net: { name: "Network+", code: "N10-009", pass: "720",
    doms: [ { c: "N1", n: "Networking Concepts", w: 23 }, { c: "N2", n: "Network Implementation", w: 20 },
            { c: "N3", n: "Network Operations", w: 19 }, { c: "N4", n: "Network Security", w: 14 },
            { c: "N5", n: "Network Troubleshooting", w: 24 } ] },
  sec: { name: "Security+", code: "SY0-801 (V8)", pass: "750", doms: [ /* S1–S5 */ ] },
};

// a question tagged with its domain, plus WHY each wrong answer is wrong
{ dom: "N5", q: "A user can ping 8.8.8.8 but can't open google.com. Most likely problem?",
  a: ["A faulty patch cable", "DNS resolution", "No DHCP address", "Wrong default gateway"], c: 1,
  e: "Reaching 8.8.8.8 proves the cable, IP and gateway work. Names aren't resolving.",
  w: ["A bad cable would stop the ping too.", null, "Without an address the ping would fail.", "The ping left the network, so the gateway works."] }
```

**Why it works:** once questions carry a domain, everything else in Cert Prep is just filtering and counting. The `w` array is what builds understanding. Knowing why the wrong options are wrong is how you beat tricky exam distractors.

**Keep it accurate:** exam codes, weights and passing scores change between versions. Check them against the official objectives on comptia.org before you rely on them. The app's were checked in November 2026: Network+ N10-009, Security+ SY0-801 (V8, launched November 17, 2026), and A+ 220-1201/220-1202 (added in Phase 12).

### Step 24: Track readiness per domain

Every answer, anywhere in the app, updates a score for its domain. Recent answers count most.

```js
function recordDomain(code, right) {
  const d = domStats[code] || { s: 0.5, n: 0 };
  d.s = d.n === 0 ? (right ? 1 : 0) : d.s * 0.8 + (right ? 0.2 : 0);
  d.n++;
  domStats[code] = d;
  save("bs_dom", domStats);
}
```

**Why it works:** this is an **exponential moving average**. Each new answer counts 20% and the old score keeps 80%, so an answer from a month ago fades away. A plain "total right ÷ total asked" would never show that you've improved.

### Step 25: Timed practice exam

The practice exam picks questions in proportion to the real domain weights, hides feedback until the end, then shows a breakdown by domain and a full review.

```js
function buildMock() {
  let picks = [];
  EXAMS[certExam].doms.forEach(d => {
    const want = Math.round(MX_N * d.w / 100);                 // e.g. 24% of 20 = 5 questions
    picks.push(...shuffle(QUIZ.filter(q => q.dom === d.c)).slice(0, want));
  });
  return shuffle(picks).map(shuffleOpts);
}

// shuffle the ANSWER order too, and keep the correct index pointing at the right answer
function shuffleOpts(q) {
  const order = shuffle(q.a.map((_, i) => i));
  return { ...q, a: order.map(i => q.a[i]), c: order.indexOf(q.c), w: q.w ? order.map(i => q.w[i]) : undefined };
}
```

**Why it works:**

- **Weighted sampling** makes the practice exam feel like the real one. Troubleshooting (24%) shows up more than Security (14%).
- **Shuffling answers is essential.** While testing, picking "always B" scored 75%, because most correct answers had been written in position 2. `shuffleOpts` builds a new order and recomputes `c` with `indexOf`, so you learn the answer, not its position.
- **No feedback until the end** trains you to commit to an answer and manage your time, as in the real exam. The review afterwards is where the learning happens.

### Step 26: Explain it back (the Feynman technique)

The learner types an explanation in their own words, then compares it with a model answer and ticks each key point they covered. Only ticking every point marks the concept as understood.

```js
{ ex: "net", t: "Why is a switch Layer 2 but a router Layer 3?",
  m: "A switch moves frames inside one network using MAC addresses (Layer 2)...",
  k: ["Switch uses MAC addresses (Layer 2)", "Router uses IP addresses (Layer 3)", "Within vs between networks"] }
```

**Why it works:** multiple-choice questions test recognition. Explaining something from memory tests understanding. Writing it out first, before seeing the model, is the important part.

### Step 27: Study streak and today's plan

Any XP-earning action marks today as a study day. The streak counts back from today, or from yesterday if you haven't studied yet today.

```js
const dayKey = (d = new Date()) => d.toLocaleDateString("en-CA");   // "2026-12-05" in LOCAL time
function studyStreak() {
  const d = new Date();
  if (!studyDays.has(dayKey(d))) d.setDate(d.getDate() - 1);   // today not done yet: streak still alive
  let n = 0;
  while (studyDays.has(dayKey(d))) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
```

**Why it works:** `toISOString()` gives the date in UTC, so for someone in Michigan, studying at 9 PM would count as tomorrow. The `en-CA` locale formats the *local* date as YYYY-MM-DD, which also sorts correctly as text. The "Today's plan" card then pulls together your streak, unmastered flashcards, mistakes to review and your weakest domain.

## Phase 10: Hands-on Labs

The Labs tab lets students *do* security work, not just read about it. It uses the game switcher from Step 18 with six labs. Everything runs in the browser, and nothing typed is sent anywhere.

### Step 28: Phishing Spotter

Each message is data: its HTML with clickable "hotspots", plus a map of which hotspots are real red flags and why. Every brand, person and domain is made up.

```js
const hs = (id, text) => `<span class="hs" data-f="${id}" tabindex="0">${text}</span>`;
const hl = (id, text, href) => `<a class="hs" data-f="${id}" data-href="${href}" href="#" tabindex="0">${text}</a>`;

{ kind: "email", phish: true,
  from: hs("from", "Lakeview College IT &lt;it-support@lakeview-coIlege.com&gt;"),
  body: `<p>${hl("link", "https://mail.lakeview.edu/verify", "http://lakeview-mail-verify.xyz/login.php")}</p>`,
  flags: { from: [true, "Capital I instead of l, and .com instead of .edu: a lookalike domain."],
           link: [true, "The link text says lakeview.edu but it really goes to lakeview-mail-verify.xyz."] } }
```

Scoring: +3 for the right call (phishing or safe), +1 for each real flag caught, −1 for each false alarm. Hovering over or focusing a link shows its real address in a preview bar, just like a mail client's status bar.

**Why it works:**

- It mixes in **safe** messages too, so students can't just report everything as phishing.
- Links use `href="#"` plus `preventDefault()`. Nothing is ever followed, and the "real" address lives in `data-href`.
- `tabindex="0"` plus an Enter/Space key handler means keyboard users can flag hotspots too.

### Step 29: Text tools and the Crypto Playground

One `TOOLS` object powers both the Crypto Playground and the CTF puzzles.

```js
const enc = new TextEncoder(), dec = new TextDecoder();
const TOOLS = {
  b64e: s => btoa(String.fromCharCode(...enc.encode(s))),                       // UTF-8 safe Base64
  b64d: s => dec.decode(Uint8Array.from(atob(s.trim()), c => c.charCodeAt(0))),
  hexe: s => [...enc.encode(s)].map(b => b.toString(16).padStart(2, "0")).join(" "),
  caesar: (s, k) => s.replace(/[a-z]/gi, ch => {
    const base = ch <= "Z" ? 65 : 97;
    return String.fromCharCode((ch.charCodeAt(0) - base + ((k % 26) + 26)) % 26 + base);
  }),
  sha256: async s => [...new Uint8Array(await crypto.subtle.digest("SHA-256", enc.encode(s)))]
    .map(b => b.toString(16).padStart(2, "0")).join(""),
};
```

**Why it works:**

- `btoa` only accepts single-byte characters, so emoji would crash it. Encoding to UTF-8 bytes with `TextEncoder` first makes Base64 work for any text.
- `((k % 26) + 26) % 26` keeps shifts positive, so the same function decrypts with a negative key.
- `crypto.subtle` is the browser's built-in crypto library. The playground also hashes your text with its last letter changed and highlights the differences. About half the characters change: the **avalanche effect**.

### Step 30: Mini CTF

12 levels that unlock in order. The puzzle data is generated *from the answers* when the page loads, so the answer and the puzzle can never disagree:

```js
{ name: "Onion Layers", pts: 25,
  ask: "This flag was ROT13'd, THEN Base64-encoded. Peel the layers.",
  data: TOOLS.b64e(TOOLS.caesar("flag{layers_like_an_onion}", 13)),
  hint: "Undo in reverse order: Base64 decode first, then ROT13.",
  ans: ["flag{layers_like_an_onion}"] }

const guess = input.value.trim().toLowerCase().replace(/\s+/g, " ");
if (!level.ans.includes(guess)) return showMsg("Not the flag");
const ctfUnlocked = i => i === 0 || ctfSolved.has(i - 1) || ctfSolved.has(i);
```

**Why it works:** normalizing the guess (trim, lowercase) avoids failing someone over a capital letter. Using a hint halves the XP, so hints are there without being free. The ethics reminder ("only hack what you own or have permission to test") sits above every level.

⚠️ **Gotcha: HTML tags inside JavaScript strings.** Level 1's puzzle contains the text `</body>`. Dev tools like VS Code's **Live Server** add their own reload script just before the *first* `</body>` in the file, so they put it inside the app's JavaScript, which breaks the whole script. Only the header shows. The fix is to write the slash and the comment opener with a backslash inside strings: `<\/body>`, `<\/html>`, `<\!--`. JavaScript reads `\/` as `/` and `\!` as `!`, so the text displays exactly the same, but no tool mistakes it for the page's real tags. Use the same trick for `</script>` in any string.

### Step 31: Password Lab

It estimates entropy as length × log₂(character pool), then applies penalties for patterns attackers try first:

```js
let bits = pw.length * Math.log2(pool);              // pool = 26 + 26 + 10 + 33 for the types used
if (COMMON_PW.includes(pw.toLowerCase())) bits = 0;
if (/(0123|1234|qwer|asdf)/i.test(pw)) bits *= 0.7;  // sequences
if (/(19|20)\d\d/.test(pw)) bits *= 0.85;            // years
const seconds = Math.pow(2, bits) / 2 / 1e10;         // 10 billion guesses per second
```

The passphrase demo uses `crypto.getRandomValues` (never `Math.random()` for anything security-related) and teaches a deeper lesson: if the attacker knows your word list, strength depends on the size of the list, not the number of letters.

### Step 32: SOC Analyst sim and Firewall Rule Builder

The **SOC sim** shows an alert and its logs, then walks through four staged questions: what's happening, what did the attacker do, what's the first response, and what would have prevented it. That's detection → analysis → containment → prevention.

The **Firewall Builder** evaluates rules exactly like a real firewall, where the first match wins:

```js
const inCidr = (ip, cidr) => {
  if (cidr === "any") return true;
  const [net, p] = cidr.split("/"), toN = s => s.split(".").reduce((a, o) => (a << 8) + +o, 0) >>> 0;
  const mask = +p === 0 ? 0 : (0xFFFFFFFF << (32 - p)) >>> 0;
  return ((toN(ip) & mask) >>> 0) === ((toN(net) & mask) >>> 0);
};
const hit = rules.findIndex(r => (r.proto === "ANY" || r.proto === t.proto)
  && inCidr(t.src, r.src) && (!r.port || +r.port === t.port));
const result = hit === -1 ? "DENY" : rules[hit].action;      // no match -> implicit deny
```

**Why it works:** `findIndex` returns the *first* rule that matches, which is precisely how firewalls behave. Challenge 3 is designed to fail if the specific DENY sits below the broad ALLOW, so students learn by doing why rule order matters. `inCidr` reuses the bit math from Step 17.

## Phase 11: Profile, daily challenge and settings

This phase adds the features that bring students back every day and make the app usable for everyone.

### Step 33: A daily challenge everyone shares

Every student should get the *same* question today, without a server. The fix is a random number generator with a seed made from today's date:

```js
function seededRandom(seed) {            // mulberry32: same seed -> same sequence, on every device
  return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}
const seed = [...dayKey()].reduce((a, c) => a * 31 + c.charCodeAt(0), 7);   // "2026-12-05" -> a number
const rnd = seededRandom(seed);
const q = pool[Math.floor(rnd() * pool.length)];
```

**Why it works:** `Math.random()` gives different numbers everywhere. A seeded generator always produces the same sequence from the same seed, so every browser picks the same question and the same answer order. Custom question packs are left out of the pool so the daily question is identical for everyone.

### Step 34: Badges

Each badge is a name plus a function that checks whether it's earned:

```js
const BADGES = [
  { id: "flag1",  ic: "🚩", n: "Flag Hunter",   d: "Capture your first CTF flag", ok: () => ctfSolved.size >= 1 },
  { id: "dragon", ic: "🐉", n: "Dragon Slayer", d: "Defeat the Boss Battle",      ok: () => load("bs_boss_wins", 0) >= 1 },
];
function checkBadges() {
  const fresh = BADGES.filter(b => !badgesGot.has(b.id) && b.ok());
  fresh.forEach(b => badgesGot.add(b.id));
  save("bs_badges", [...badgesGot]);
  if (fresh.length) toast(`🏅 Badge unlocked: ${fresh.map(b => b.n).join(", ")}`);
}
```

Call `checkBadges()` at the end of `addXP()`, so every reward also checks every badge.

**Why it works:** storing the *rule* as a function (`ok`) keeps all 18 badges in one readable list, and adding a badge is one line.

### Step 35: Accessibility settings

The CSS variables from Step 2 pay off: a light theme is just a new set of values.

```css
html.light { --bg: #f4f6fb; --panel: #ffffff; --text: #141a2b; --accent: #0b8a6f; /* ... */ }
.reduce-motion *, .reduce-motion *::before, .reduce-motion *::after { animation: none !important; transition: none !important; }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
:focus-visible { outline: 2px solid var(--accent-2); outline-offset: 2px; }
```

```js
root.classList.toggle("light", settings.theme === "light");
root.style.fontSize = settings.size + "%";     // all sizes in rem/em scale with it
```

**Why it works:** because every color is a variable, one class on `<html>` re-themes the whole app. Text size scales everything sized in `rem`. Reduced motion respects the user's setting *and* their operating system's preference. `:focus-visible` shows a clear outline for keyboard users without showing it on mouse clicks.

### Step 36: Backup and restore with a progress code

`localStorage` lives in one browser, so a progress code lets students move between devices:

```js
function progressCode() {
  const data = {};
  for (let i = 0; i < localStorage.length; i++) {
    const k = localStorage.key(i);
    if (k.startsWith("bs_")) data[k] = localStorage.getItem(k);   // every ByteSized key
  }
  return "BYTESIZED1:" + TOOLS.b64e(JSON.stringify(data));
}
```

**Why it works:** prefixing every key with `bs_` since Step 11 makes this easy: you know exactly which keys belong to the app. The `BYTESIZED1:` prefix lets restore reject random text, and the `1` leaves room for a future format. Restore asks for a second click before it replaces anything.

## Phase 12: Class features: A+, question packs and a leaderboard

### Step 37: Add a new exam in minutes

Because Cert Prep is data-driven (Step 23), adding CompTIA A+ needed no new logic: two entries in `EXAMS` (Core 1 = 220-1201, pass 675; Core 2 = 220-1202, pass 700), domain codes A1–A5 and B1–B4, 23 tagged questions and 6 explain-it-back prompts. That's the payoff of separating data from logic.

### Step 38: Instructor question packs (and a real security lesson)

Instructors paste one question per line: `Question | Right answer | Wrong 1 | Wrong 2 | Wrong 3 | Explanation`.

```js
const escHtml = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
function parsePack(text) {
  return text.split(/\r?\n/).filter(l => l.trim() && !l.startsWith("#")).map(line => {
    const parts = line.split("|").map(p => p.trim());
    if (parts.length < 4 || parts.length > 6 || parts.some(p => !p)) return null;   // bad line
    const [q, right] = parts, wrongs = parts.slice(2, -1), expl = parts[parts.length - 1];
    return { q: escHtml(q), a: [right, ...wrongs].map(escHtml), c: 0, e: escHtml(expl), dom: "X" };
  }).filter(Boolean);
}
```

**Why it works:** the quiz renders questions with `innerHTML`, which is fine for questions *you* wrote but dangerous for text someone pastes in. Escaping `& < > " '` turns `<script>` into harmless text. This is the most important security habit in web development: **never trust input**. The right answer always goes first, and `shuffleOpts` (Step 25) mixes the order.

### Step 39: Class leaderboard and cloud save (claude.ai only)

When the app runs as a shared claude.ai page, it can use a small shared database. The code asks for it and falls back gracefully when it isn't there, such as on GitHub Pages:

```js
let DB = null, MY_ID = null;
(async () => {
  try {
    if (!window.claude || typeof window.claude.use !== "function") throw 0;   // not on claude.ai
    const [db, user] = await Promise.all([window.claude.use("db"), window.claude.use("user")]);
    DB = db; if (user) MY_ID = await user.id();
  } catch {}
  initCloud();   // hides the leaderboard and shows a note when DB is null
})();

// one live subscription, set up once
DB.collection("leaderboard").onSnapshot(snap => { lbEntries = snap.docs.map(d => ({ id: d.id, ...d.data() })); renderLeaderboard(); });
// post my score to my own document
await DB.doc("leaderboard/" + MY_ID).set({ nick, cls, xp, badges, flags, streak, t: Date.now() });
```

**Why it works:**

- **Progressive enhancement:** every other feature works without the database. The leaderboard only appears when it's available.
- Each student writes only their own document (`leaderboard/<their id>`), enforced by access rules on the page. Only the owner can remove entries.
- Other students' nicknames are shown with `textContent`, never `innerHTML`. Shared data is untrusted input, just like question packs.
- Students choose a nickname, so no real names are needed.
- **Limitation:** posting needs Contributor access to the claude.ai page. People outside the owner's organization can view the board but not post.

## Phase 13: Credits, disclaimer and publishing to GitHub

The last phase makes ByteSized ready to share publicly: credit where it's due, a clear disclaimer, and a home on GitHub with a free live site.

### Step 40: Add the credits and disclaimer footer

At the bottom of `.wrap`, after the last `<section>`:

```html
<footer class="site-footer">
  <div class="credits">💡 Idea by <b>Brecon</b> · 💻 Code by <b>Claude</b> (Anthropic)</div>
  <details>
    <summary>Disclaimer</summary>
    <ul>
      <li><b>For learning only.</b> Not official training material, and no guarantee of passing any exam.</li>
      <li><b>Not affiliated</b> with, sponsored by or endorsed by CompTIA, Cisco or any other organization named.</li>
      <li><b>Exam details change.</b> Checked on comptia.org in November 2026. Confirm before you book.</li>
      <li><b>Practice questions are original</b> and are not real exam questions.</li>
      <li><b>Fictional examples.</b> Lab companies, people, emails and domains are made up.</li>
      <li><b>Hack ethically.</b> Only test systems you own or have written permission to test.</li>
      <li><b>Your data stays with you.</b> Progress is saved in your browser, and Lab input never leaves the page.</li>
    </ul>
  </details>
</footer>
```

**Why it works:** the footer sits outside every `<section>`, so it shows on every tab. `<details>` keeps the disclaimer one click away without cluttering the page. Being clear about who made the app, what it is and what it isn't builds trust, and protects you when you share it.

### Step 41: Organize the repository

A tidy repo is part of your portfolio. Use this layout:

| File | Purpose |
| --- | --- |
| `index.html` | The whole app. GitHub Pages serves it as the home page |
| `README.md` | What it is, features, how to run it, credits and disclaimer. GitHub shows this on the repo's front page |
| `docs/BUILD_GUIDE.md` | This guide, so others can learn from it |
| `LICENSE` | Says how others may use the code (MIT is a common, permissive choice) |
| `.nojekyll` | An empty file that tells GitHub Pages to serve files as they are |
| `extras/bytesized.py` | The bonus Python terminal version from the end of this guide |

### Step 42: Push to GitHub and turn on GitHub Pages

**Option A: the GitHub website (no command line)**

1. Sign in at github.com and click **New repository**. Name it `bytesized`, set it to **Public**, and don't add a README (you have one).
2. On the empty repo page, click **uploading an existing file**, drag in all the files and the `docs` folder, and click **Commit changes**.

**Option B: the command line (good Git practice)**

```bash
cd bytesized
git init
git add .
git commit -m "ByteSized v2: tech, cyber and networking study app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/bytesized.git
git push -u origin main
```

**Turn on the live site:**

1. In the repo, go to **Settings → Pages**.
2. Under **Build and deployment**, set Source to **Deploy from a branch**, then choose branch `main` and folder `/ (root)`. Click **Save**.
3. After a minute or two, the site is live at `https://YOUR-USERNAME.github.io/bytesized/`. Add that link to your README and your portfolio site.

**Good to know:**

- Everything works on GitHub Pages **except the class leaderboard and cloud save**, which need claude.ai's shared database (Step 39). The app hides them and shows a short note instead.
- Progress on the GitHub site is separate from progress on the claude.ai page, because they're different websites. Use the progress code (Step 36) to move between them.
- When you change the app, commit again and GitHub Pages updates automatically.

### Step 43: From the zip file to GitHub with VS Code

This is the workflow most developers use day to day: unzip the project, open it in VS Code, then publish and update it on GitHub without leaving the editor. It takes about 15 minutes the first time.

**What you need:**

- [VS Code](https://code.visualstudio.com/)
- [Git](https://git-scm.com/downloads). VS Code uses it behind the scenes. On a Mac, Git may already be installed. Restart VS Code after installing it.
- A free [GitHub](https://github.com/) account
- `bytesized-github.zip`

#### 1. Unzip the project

- **Windows:** right-click `bytesized-github.zip` → **Extract All** → **Extract**.
- **Mac:** double-click the zip.

You now have a `bytesized` folder containing `index.html`, `README.md`, `LICENSE`, `docs` and `extras`. Move it somewhere easy to find, such as `Documents/Projects`.

⚠️ Always work in the **unzipped** folder. Never upload the `.zip` file itself to GitHub.

#### 2. Open the folder in VS Code

1. In VS Code, choose **File → Open Folder…** and select the `bytesized` folder itself, not the folder above it.
2. If asked "Do you trust the authors of the files in this folder?", click **Yes, I trust the authors**.
3. The **Explorer** panel on the left now lists the project's files.

#### 3. Preview it while you work

1. Open the **Extensions** panel (`Ctrl+Shift+X`, or `Cmd+Shift+X` on Mac), search for **Live Server** and click **Install**.
2. Right-click `index.html` in the Explorer and choose **Open with Live Server**. The app opens in your browser.
3. Every time you save a file (`Ctrl+S` / `Cmd+S`), the browser reloads with your changes.

#### 4. Tell Git who you are (one time only)

Open the built-in terminal with **Terminal → New Terminal** and run:

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

The first line checks that Git is installed: you should see a version number. Use the same email as your GitHub account, or the private "noreply" address GitHub gives you under **Settings → Emails**.

#### 5. Publish to GitHub from VS Code

1. Open the **Source Control** panel (`Ctrl+Shift+G` / `Cmd+Shift+G`), the branching icon on the left.
2. Click **Publish to GitHub**.
3. VS Code asks to sign in to GitHub. Click **Allow**, approve it in your browser, then return to VS Code.
4. Choose **Publish to GitHub public repository** and name it `bytesized`. GitHub Pages needs a public repo on a free account.
5. When asked which files to include, keep them all ticked and click **OK**.
6. VS Code creates the repository, makes the first commit and uploads everything. Click **Open on GitHub** to see it, with your README on the front page.

If you see **Initialize Repository** instead of Publish to GitHub, click it. Then type a message such as `Initial commit` in the box at the top of Source Control, click **Commit**, and then click **Publish Branch**.

#### 6. Turn on the live site

Follow "Turn on the live site" in Step 42: in the repository on GitHub, go to **Settings → Pages**, choose **Deploy from a branch**, then `main` and `/ (root)`, and click **Save**. Then put the site link at the top of `README.md`. That edit is your first practice of the everyday loop below.

#### 7. The everyday loop: edit → commit → sync

1. **Edit and save** files. Changed files show an **M** (modified) or **U** (new) next to them, and a number appears on the Source Control icon.
2. In **Source Control**, click a file to see a side-by-side diff of exactly what changed.
3. Type a short message that describes the change, for example `Add a third SOC case` or `Fix typo in DNS lesson`.
4. Click **Commit**, then **Sync Changes** to push it to GitHub.
5. GitHub Pages updates the live site within a minute or two.

**Why it works:** each commit is a saved snapshot with a message, so GitHub becomes a full history of the project. You can see what changed and when, and undo mistakes. Committing small, clear changes often is a habit employers look for when they browse your GitHub.

#### Troubleshooting

| Problem | Fix |
| --- | --- |
| "Git not found" or no Source Control buttons | Install Git, then fully restart VS Code |
| "Please tell me who you are" when committing | Run the two `git config` commands in part 4 |
| Sign-in to GitHub fails | Click the **Accounts** icon (bottom left) → **Sign in with GitHub** and try again |
| The live site shows a 404 | Wait two minutes, then check that `index.html` sits at the top of the repo, not inside a `bytesized` subfolder, and that Pages uses `main` and `/ (root)` |
| "Sync Changes" is rejected | Someone changed the repo on GitHub (maybe you, in the browser). Click **Sync Changes** again: VS Code pulls their changes first, then pushes yours |
| The leaderboard is missing on GitHub Pages | That's expected. It only works on claude.ai (Step 39) |

**Only the header shows under Live Server** (stray code such as `hint: "Comments start with` at the bottom): you have a copy from before December 5, 2026. Download the latest zip, or apply the Step 30 gotcha fix.

## Bonus: the Python version, glossary and challenges

### ByteSized in Python (terminal)

This rebuilds the core of the app in about 50 lines, using the same data design you learned in Phase 3. Save it as `bytesized.py` and run `python bytesized.py`.

```python
import random

FACTS = [
    {"cat": "Networking", "text": "The first ARPANET message was 'LO'. The system crashed after 2 letters."},
    {"cat": "Cyber", "text": "A zero-day is a flaw the vendor has had zero days to fix."},
    {"cat": "Tech", "text": "The first computer 'bug' was a real moth, found in 1947."},
]

QUIZ = [
    {"q": "Which port does HTTPS use?", "a": ["80", "443", "22", "53"], "c": 1, "e": "HTTPS uses 443."},
    {"q": "What does DNS do?", "a": ["Encrypts traffic", "Turns names into IPs", "Blocks malware", "Assigns MACs"], "c": 1, "e": "DNS is the internet's phone book."},
    {"q": "How many bits in IPv4?", "a": ["16", "32", "64", "128"], "c": 1, "e": "4 octets x 8 bits = 32."},
]

def fun_fact():
    fact = random.choice(FACTS)
    print(f"\n[{fact['cat']}] {fact['text']}\n")

def quiz():
    score = 0
    questions = random.sample(QUIZ, len(QUIZ))   # shuffled copy
    for n, q in enumerate(questions, start=1):
        print(f"\nQ{n}: {q['q']}")
        for i, option in enumerate(q["a"], start=1):
            print(f"  {i}. {option}")
        answer = input("Your answer (number): ").strip()
        if answer.isdigit() and int(answer) - 1 == q["c"]:
            print("Correct!", q["e"])
            score += 1
        else:
            print("Not quite.", q["e"])
    print(f"\nYou scored {score}/{len(questions)}")

def binary_game():
    target = random.randint(0, 255)
    guess = input(f"\nWrite {target} in 8-bit binary: ").strip()
    correct = format(target, "08b")
    print("Correct!" if guess == correct else f"It's {correct}")

while True:
    choice = input("\n1) Fun fact  2) Quiz  3) Binary game  q) Quit: ").strip().lower()
    if choice == "1": fun_fact()
    elif choice == "2": quiz()
    elif choice == "3": binary_game()
    elif choice == "q": break
```

| JavaScript (web app) | Python (terminal) |
| --- | --- |
| `FACTS[Math.floor(Math.random() * FACTS.length)]` | `random.choice(FACTS)` |
| `shuffle(QUIZ)` (Fisher-Yates) | `random.sample(QUIZ, len(QUIZ))` |
| `bits.reduce(...)` | `format(target, "08b")` |
| Click events | `input()` in a `while` loop |
| `` `Score: ${score}` `` | `f"Score: {score}"` |

### Glossary

| Term | Plain meaning |
| --- | --- |
| DOM | The browser's live model of your page, which JavaScript reads and changes |
| Event listener | A function that waits for something (a click) and then runs |
| Event delegation | One listener on a parent handling clicks for all its children |
| State | Variables that remember what's happening right now |
| Render | Redrawing the screen from data and state |
| Template literal | A backtick string with `${...}` slots, like a Python f-string |
| Hash routing | Using `#name` in the URL to switch views |
| localStorage | Small storage in the browser that survives refreshes |
| CSS variable | A named value such as `--accent` that is reused across styles |
| Media query | CSS rules that apply only at certain screen sizes |

### Next-step challenges

Ideas for version 3, roughly easiest first.

- [x] ~~Caesar cipher toy~~ and ~~subnet calculator~~: built in Phases 7 and 10.
- [ ] **Timed quiz mode:** add a per-question timer to the regular Quiz, reusing the Boss Battle timer from Step 22.
- [ ] **Move the data into `data.json`** and load it with `fetch()`. This works on GitHub Pages.
- [ ] **More SOC cases:** write a third case (e.g. an impossible-travel login) using the SOC data format from Step 32.
- [ ] **Drag-and-drop OSI Stacker:** replace taps with the HTML Drag and Drop API, like a real performance-based question.
- [ ] **Python stretch:** extend `bytesized.py` with a subnet calculator using Python's built-in `ipaddress` module.
- [ ] **Automated tests:** write a Playwright script that clicks through every tab and fails on any console error.
