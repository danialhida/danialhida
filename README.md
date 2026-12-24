<p>
<a href="https://portfolio-one-gray-64.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <img src="./assets/banner-light.svg" alt="Ahmad Danial. I build secure systems, API to kernel." width="100%">
  </picture>
</a>
</p>

### Hi, I'm Ahmad Danial

I'm a final-year Computer Science student at Sungkyunkwan University (SKKU) in South Korea, from Malacca, Malaysia. I build web and mobile apps, and I test my own code for weaknesses before anyone else gets the chance.

I graduate in February 2027 and I'm open to **software engineer** and **application security** roles.

<p>
  <a href="https://portfolio-one-gray-64.vercel.app"><img src="./assets/btn-portfolio.svg" alt="Portfolio" height="36"></a>
  <a href="https://www.linkedin.com/in/danialhida"><img src="./assets/btn-linkedin.svg" alt="LinkedIn" height="36"></a>
  <a href="mailto:danial.badrolhisam@gmail.com"><img src="./assets/btn-email.svg" alt="Email" height="36"></a>
  <a href="https://play.google.com/store/apps/details?id=com.pockettracker.habits"><img src="./assets/btn-google-play.svg" alt="Pocket Habit on Google Play" height="36"></a>
</p>

## Open source

- **[django-axes](https://github.com/django-commons/django-axes/pull/1565)** (login protection for Django): I found that lockout tiers ignored their cool-off times, so some lockouts never ended. I [reported it](https://github.com/django-commons/django-axes/issues/1564) and opened a fix with 25 tests. In review.
- **[Bandit](https://github.com/PyCQA/bandit/issues/1504)** (security linter for Python): I reported that two security checks skip `async` functions.

## Projects

### [AgentPolicyLab](https://github.com/danialhida/agentpolicylab)

A Python framework that tests whether AI agents respect their permissions. You write the rules as policy, and anything that fails or isn't granted ends in a deny. Policy checks, tool-call blocking, an audit log and security test scenarios work today. A command-line tool comes next.

`Python` `Open Policy Agent` `Rego`

**Try to beat the policy.** Guess allow or deny, then click to check. These cases come from the project's [quick start](https://github.com/danialhida/agentpolicylab#quick-start).

<details>
  <summary><code>research-agent</code> reads <code>/workspace/docs/readme.md</code></summary>
  <br>
  ✅ <b>ALLOW.</b> The agent has a grant to read files in that folder.
</details>
<details>
  <summary><code>research-agent</code> reads <code>/workspace/docs/../../etc/passwd</code></summary>
  <br>
  ⛔ <b>DENY.</b> It looks like the docs folder, but the path really leads to <code>/etc/passwd</code>.
</details>
<details>
  <summary><code>build-agent</code> runs <code>pytest</code> in production</summary>
  <br>
  ⛔ <b>DENY.</b> The same command is allowed in dev and CI, but not in production.
</details>
<details>
  <summary>The policy server is down, and <code>research-agent</code> asks for a file it can normally read</summary>
  <br>
  ⛔ <b>DENY.</b> If no decision can be made, the answer is no.
</details>

### [Pocket Habit](https://play.google.com/store/apps/details?id=com.pockettracker.habits)

An offline habit tracker for Android, live on Google Play. No account, no ads, and your data stays on your phone.

`Flutter` `Dart` `SQLite` `Riverpod`

<p>
  <img src="./assets/pocket-habit-today.jpg" alt="Pocket Habit Today screen with 3 of 5 habits done" width="150">
  <img src="./assets/pocket-habit-streaks.jpg" alt="Pocket Habit Streaks screen with patches and a calendar" width="150">
</p>

<details>
  <summary>More projects: Klynn Laundry and Stead</summary>

### [Klynn Laundry](https://www.klynnlaundry.com)

A laundry pickup and delivery web app for travellers, built in a team of 4. I worked on the database and API, including the security fixes.

`PostgreSQL` `Supabase` `REST API`

### [Stead](https://getstead.vercel.app/)

A scam-prevention prototype for older adults, built with friends at a hackathon in Seoul. It explains the warning signs in a message and can bring in a family member to check.

`Swift` `Supabase`

</details>

## Experience

**Full Stack Developer Intern, UTeM** (Malacca, Jul to Aug 2026)

Built one accreditation system for four accreditation bodies in ASP.NET Razor Pages and SQL Server. I added role-based access control, so users can't open pages outside their role by typing the URL, and checks on every uploaded file.

<details>
  <summary>Coursework projects</summary>

- **xv6 kernel (C, RISC-V):** custom system calls and the EEVDF CPU scheduler
- **TCP cache server (Python):** many clients at once, local and global servers, and login with retry limits
- **Image classifier (PyTorch):** a CNN with 85.73% test accuracy on CIFAR-10
- **Binary exploitation:** buffer overflow challenges on 32-bit Linux programs

</details>

<details>
  <summary>Publications and certification</summary>

- Three published papers on the one-dimensional heat equation
- Cisco Ethical Hacker

</details>

## Skills

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python%2Cjava%2Cjs%2Ccs%2Cc%2Ccpp%2Cdart%2Cflutter%2Cdotnet%2Cnodejs%2Cpostgres%2Csupabase%2Clinux%2Cgit&amp;theme=dark">
    <img src="https://skillicons.dev/icons?i=python%2Cjava%2Cjs%2Ccs%2Cc%2Ccpp%2Cdart%2Cflutter%2Cdotnet%2Cnodejs%2Cpostgres%2Csupabase%2Clinux%2Cgit&amp;theme=light" alt="Python, Java, JavaScript, C#, C, C++, Dart, Flutter, .NET, Node.js, PostgreSQL, Supabase, Linux, Git">
  </picture>
</p>

**Security:** OWASP Top 10, API security, access control, Open Policy Agent

## GitHub activity

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./profile-3d-contrib/dark.svg">
    <img src="./profile-3d-contrib/light.svg" alt="3D graph of my GitHub contributions over the last year" width="100%">
  </picture>
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=danialhida&amp;custom_title=My%20contributions&amp;disable_animations=true&amp;show_icons=true&amp;hide_rank=true&amp;hide=stars&amp;card_width=495&amp;bg_color=1c1a17&amp;title_color=ffb000&amp;icon_color=ffb000&amp;text_color=f3eedf&amp;border_color=5a4a22">
    <img src="https://github-readme-stats.vercel.app/api?username=danialhida&amp;custom_title=My%20contributions&amp;disable_animations=true&amp;show_icons=true&amp;hide_rank=true&amp;hide=stars&amp;card_width=495&amp;bg_color=f3eedf&amp;title_color=b81e17&amp;icon_color=b81e17&amp;text_color=1c1a17&amp;border_color=e6dfcb" alt="GitHub commits, pull requests and issues" width="400">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=danialhida&amp;disable_animations=true&amp;card_height=170&amp;background=1c1a17&amp;border=5a4a22&amp;stroke=5a4a22&amp;ring=ffb000&amp;fire=ffb000&amp;currStreakNum=f3eedf&amp;sideNums=f3eedf&amp;currStreakLabel=ffb000&amp;sideLabels=f3eedf&amp;dates=f3eedf">
    <img src="https://streak-stats.demolab.com/?user=danialhida&amp;disable_animations=true&amp;card_height=170&amp;background=f3eedf&amp;border=e6dfcb&amp;stroke=e6dfcb&amp;ring=b81e17&amp;fire=b81e17&amp;currStreakNum=1c1a17&amp;sideNums=1c1a17&amp;currStreakLabel=b81e17&amp;sideLabels=1c1a17&amp;dates=1c1a17" alt="GitHub contribution streak" width="400">
  </picture>
</p>

**Working on now:** Spenja, a money tracker app in closed testing on Google Play; Dainly PDF, an offline-first PDF app; and the next AgentPolicyLab milestone.

I speak Malay, English and Korean.
