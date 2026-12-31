<p>
  <a href="https://danialhida.my/">
    <picture>
      <source media="(max-width: 600px)" srcset="./assets/header-narrow.svg">
      <img src="./assets/header.svg" alt="Danial. Building and breaking software, from API to kernel. An exploded view of five layers: app, API, network, kernel and memory." width="100%">
    </picture>
  </a>
</p>

I'm Danial, a Computer Science student at Sungkyunkwan University (SKKU) in South Korea, originally from Malacca, Malaysia. I graduate in 2027 and I'm looking for work in **security** or **software engineering**.

I like knowing how a system works all the way down. The diagram above is the short version: every layer in it is something I've built on or broken into for a project, a course or an internship.

<p>
  <a href="https://danialhida.my/"><img src="./assets/btn-portfolio.svg" alt="Portfolio" height="36"></a>
  <a href="https://www.linkedin.com/in/danialhida/"><img src="./assets/btn-linkedin.svg" alt="LinkedIn" height="36"></a>
</p>

<img src="./assets/rule.svg" alt="" width="100%">

## How I work

| Principle | Where you can see it |
| :-- | :-- |
| **Understand it before changing it** | My [django-axes fix](https://github.com/django-commons/django-axes/pull/1565) keeps the failure count after a lockout ends. Resetting it looked simpler, but an attacker could then wait out the short lockout forever and never reach the long one. |
| **Build something that runs** | [Pocket Habit](https://play.google.com/store/apps/details?id=com.pockettracker.habits) and [Spenja](https://play.google.com/store/apps/details?id=com.spenja.app) are on Google Play. |
| **Look for the way it fails** | AgentPolicyLab replays [attacks written as files](https://github.com/danialhida/agentpolicylab/tree/main/scenarios), including path traversal, symlink escapes and forged calls. |
| **Keep the parts separate** | Its policy, guard and audit log are [separate packages](https://github.com/danialhida/agentpolicylab/blob/main/docs/architecture.md), so the policy engine can be swapped. |
| **Write down what it can't do** | It has a [limitations page](https://github.com/danialhida/agentpolicylab/blob/main/docs/limitations.md) as well as a threat model. |

<img src="./assets/rule.svg" alt="" width="100%">

## Selected projects

### [AgentPolicyLab](https://github.com/danialhida/agentpolicylab)

**Tests whether an AI agent can do more than it's allowed to.** An agent that reads untrusted text can be tricked, so its permissions have to hold even when the agent doesn't. AgentPolicyLab sits between the agent and its tools and checks every call against a written policy.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/agentpolicylab-flow-narrow.svg">
    <img src="./assets/agentpolicylab-flow.svg" alt="How a tool call is checked: the agent asks for a tool, ToolGuard matches it, Authorizer validates the request, Open Policy Agent decides, the audit log saves the decision, then the tool runs. A failure at any check ends in a deny." width="100%">
  </picture>
</p>

I designed and wrote all of it: the Python framework, the Rego policy, a hash-chained audit log in SQLite, and 11 test scenarios. It's early work with no independent security review yet, and the command-line tool is still to come.

`Python` `Open Policy Agent` `Rego` `SQLite` `GitHub Actions`

**Try to beat the policy.** Guess allow or deny, then open the answer. These cases come from the project's [quick start](https://github.com/danialhida/agentpolicylab#quick-start).

<details>
  <summary><code>research-agent</code> reads <code>/workspace/docs/readme.md</code></summary>
  <br>
  <b>ALLOW.</b> This agent is allowed to read files in that folder.
</details>
<details>
  <summary><code>research-agent</code> reads <code>/workspace/docs/../../etc/passwd</code></summary>
  <br>
  <b>DENY.</b> The path starts in the docs folder but ends up at <code>/etc/passwd</code>.
</details>
<details>
  <summary><code>build-agent</code> runs <code>pytest</code> in production</summary>
  <br>
  <b>DENY.</b> It can run the same command in dev and CI, but not in production.
</details>
<details>
  <summary>The policy server is down, and <code>research-agent</code> asks for a file it can normally read</summary>
  <br>
  <b>DENY.</b> With no policy server there's no decision, so the answer is no.
</details>

### [UTeM e-Accreditation System](https://danialhida.my/#project/utem-e-accreditation)

**One system for four accreditation bodies, deployed on the university's server.** I built the frontend and backend during my internship at UTeM in Malacca (July to August 2026). Each body's staff should only reach their own work, so access is checked by role on the server and typing another page's URL doesn't get you in. Uploads are checked by file signature and stored outside the web root.

`C#` `ASP.NET Razor Pages` `SQL Server` · code is private

### [Pocket Habit](https://play.google.com/store/apps/details?id=com.pockettracker.habits)

**An offline habit tracker for Android, live on Google Play.** Habits are personal, so there's no account, no ads, and the data stays in a local database on the phone. I designed, built and released it myself.

`Flutter` `Dart` `SQLite` `Riverpod` · code is private

<details>
  <summary>Screenshots</summary>
  <br>
  <img src="./assets/pocket-habit-today.jpg" alt="Pocket Habit Today screen with 3 of 5 habits done" width="180">
  <img src="./assets/pocket-habit-streaks.jpg" alt="Pocket Habit Streaks screen with patches and a calendar" width="180">
</details>

### [Spenja](https://play.google.com/store/apps/details?id=com.spenja.app)

**An Android expense tracker, live on Google Play.** It splits a monthly budget into a daily amount, so you can see what's left to spend today. Receipts are read on the phone and the picture is never uploaded. If you link your bank's app, it can turn payment notifications into entries for you to check. I designed, built and released it myself.

`Flutter` `Dart` `Kotlin` `SQLite` `Riverpod` · code is private

<details>
  <summary>Screenshots</summary>
  <br>
  <img src="./assets/spenja-home.jpg" alt="Spenja Home screen with the money left drawn as a pocket holding two cards and coins" width="180">
  <img src="./assets/spenja-plan.jpg" alt="Spenja Plan screen with what is free to spend in December and the bills coming up" width="180">
</details>

### [Klynn Laundry](https://www.klynnlaundry.com)

**Laundry pickup and delivery for travellers, built in a team of 4.** I owned the database and the API: the PostgreSQL schema, the endpoints the frontend calls, and the defences against SQL injection, XSS and CSRF.

`PostgreSQL` `Supabase` `REST API` · code is private

<details>
  <summary>Also: Stead, a hackathon prototype</summary>
  <br>

[Stead](https://getstead.vercel.app/) helps older adults avoid scams. It explains the warning signs in a message and can ask a family member to check it. I built it with friends at a hackathon in Seoul, using Swift and Supabase.

</details>

<img src="./assets/rule.svg" alt="" width="100%">

## Security research

### Bugs found in open source

| Project | What I found |
| :-- | :-- |
| **[django-axes](https://github.com/django-commons/django-axes/pull/1565)**<br>login protection for Django | Lockout tiers ignored their cool-off times, so some lockouts never ended. I [reported it](https://github.com/django-commons/django-axes/issues/1564) and wrote a fix with 25 tests.<br>**Status:** fix in review |
| **[installer](https://github.com/pypa/installer/pull/381)**<br>installs Python wheels | Values in a wheel's `entry_points.txt` were expanded while being read, so a few hundred bytes could grow into a very large string. I sent a fix with a regression test.<br>**Status:** fix in review |
| **[Bandit](https://github.com/PyCQA/bandit/issues/1504)**<br>security linter for Python | Two checks, B107 and B503, never run on `async` functions.<br>**Status:** reported, still open |

### Course labs

- [Binary exploitation](https://danialhida.my/#project/binary-exploitation): stack overflows and shellcode on 32-bit Linux programs, using GDB-PEDA and pwntools
- [xv6 kernel](https://danialhida.my/#project/xv6-kernel): custom system calls and the EEVDF CPU scheduler, in C on RISC-V
- [Computer Networks](https://github.com/danialhida/computer-networks): five client and server programs in plain Python sockets, including HTTP, DNS and a [multi-client cache server](https://www.danialhida.my/projects/tcp-cache-server/). I later went back to fix their security holes, such as a calculator that ran any code a client sent
- [Android Lab](https://github.com/danialhida/android-lab): a moon phase viewer and a table booking app in Kotlin, later corrected, tested and redesigned

The code for Computer Networks and Android Lab is public. The first two links go to short write-ups, and their code isn't public.

<img src="./assets/rule.svg" alt="" width="100%">

## Technical domains

| Area | What I've done, and what I'm exploring |
| :-- | :-- |
| **Security** | Policy enforcement, upstream bug fixes, access control, binary exploitation labs<br>**Exploring:** SOC work and SIEM, threat intelligence, vulnerability assessment |
| **Software and backend** | An internship system, REST APIs, two released Android apps<br>**Exploring:** packaging AgentPolicyLab as a command-line tool |
| **Networking** | A multi-client TCP server, SDN coursework<br>**Exploring:** network engineering |
| **Systems** | xv6 scheduler and system calls, x86 stack overflows<br>**Exploring:** systems engineering |
| **Data and automation** | [CIFAR-10 image classifier](https://danialhida.my/#project/cifar10-cnn) in PyTorch, CI for AgentPolicyLab<br>**Exploring:** deep learning |

## Tools I've used

| Area | Tools |
| :-- | :-- |
| **Languages** | Python, Java, JavaScript, C, C++, C#, Dart, Kotlin, Rego, x86 Assembly |
| **Backend** | ASP.NET Razor Pages, Node.js, REST APIs |
| **Databases** | PostgreSQL, Supabase, SQL Server, SQLite |
| **Security** | Open Policy Agent, GDB-PEDA, pwntools |
| **Networking** | TCP sockets, SDN, NS3 |
| **Environment** | Linux, Git, GitHub Actions, pytest, Android Studio |

<details>
  <summary>Certifications, publications and languages</summary>

- Google Cybersecurity Professional Certificate
- Cisco Ethical Hacker
- Three published papers on the one-dimensional heat equation
- I speak Malay, English and conversational Korean

</details>

<img src="./assets/rule.svg" alt="" width="100%">

## Activity

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="./cards/activity-narrow.svg">
    <img src="./cards/activity.svg" alt="My GitHub contributions over the last 12 months, with a chart by weekday" width="100%">
  </picture>
</p>

<details>
  <summary>The same year as a 3D graph</summary>
  <br>
  <img src="./profile-3d-contrib/dark.svg" alt="3D graph of my GitHub contributions over the last year" width="100%">
</details>

<sub>Both are drawn from GitHub's own data by a <a href="./.github/workflows/3d-graph.yml">daily workflow</a> in this repository. The totals include private work.</sub>

## Contact

[danialhida.my](https://danialhida.my/) · [LinkedIn](https://www.linkedin.com/in/danialhida/) · [GitHub](https://github.com/danialhida)
