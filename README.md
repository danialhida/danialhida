<p>
<a href="https://portfolio-one-gray-64.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <img src="./assets/banner-light.svg" alt="Ahmad Danial. I build secure systems, API to kernel." width="100%">
  </picture>
</a>
</p>

### Hi, I'm Ahmad Danial

I'm from Malacca, Malaysia, and I'm in my final year of Computer Science at Sungkyunkwan University (SKKU) in South Korea. I build web and mobile apps, and I try to break my own code before anyone else does.

I graduate in February 2027 and I'm open to **software engineer** and **application security** roles.

<p>
  <a href="https://portfolio-one-gray-64.vercel.app"><img src="./assets/btn-portfolio.svg" alt="Portfolio" height="36"></a>
  <a href="https://www.linkedin.com/in/danialhida"><img src="./assets/btn-linkedin.svg" alt="LinkedIn" height="36"></a>
  <a href="mailto:danial.badrolhisam@gmail.com"><img src="./assets/btn-email.svg" alt="Email" height="36"></a>
  <a href="https://play.google.com/store/apps/details?id=com.pockettracker.habits"><img src="./assets/btn-google-play.svg" alt="Pocket Habit on Google Play" height="36"></a>
</p>

## Open source

- **[django-axes](https://github.com/django-commons/django-axes/pull/1565)** adds login protection to Django. I found that its lockout tiers ignored their cool-off times, so some lockouts never ended. I [reported it](https://github.com/django-commons/django-axes/issues/1564) and opened a fix with 25 tests, which is still in review.
- **[Bandit](https://github.com/PyCQA/bandit/issues/1504)** is a security linter for Python. I reported that two of its security checks skip `async` functions.

## Projects

### [AgentPolicyLab](https://github.com/danialhida/agentpolicylab)

A Python framework for testing whether AI agents stick to their permissions. You write the rules as policy, and if something isn't granted or a check fails, the agent is denied. Policy checks, tool-call blocking, the audit log and the security test scenarios already work. Next up is a command-line tool.

`Python` `Open Policy Agent` `Rego`

**Try to beat the policy.** Guess allow or deny, then click to see if you got it. The cases are from the project's [quick start](https://github.com/danialhida/agentpolicylab#quick-start).

<details>
  <summary><code>research-agent</code> reads <code>/workspace/docs/readme.md</code></summary>
  <br>
  ✅ <b>ALLOW.</b> This agent is allowed to read files in that folder.
</details>
<details>
  <summary><code>research-agent</code> reads <code>/workspace/docs/../../etc/passwd</code></summary>
  <br>
  ⛔ <b>DENY.</b> The path starts in the docs folder but ends up at <code>/etc/passwd</code>.
</details>
<details>
  <summary><code>build-agent</code> runs <code>pytest</code> in production</summary>
  <br>
  ⛔ <b>DENY.</b> It can run the same command in dev and CI, but not in production.
</details>
<details>
  <summary>The policy server is down, and <code>research-agent</code> asks for a file it can normally read</summary>
  <br>
  ⛔ <b>DENY.</b> With no policy server there's no decision, so the answer is no.
</details>

### [Pocket Habit](https://play.google.com/store/apps/details?id=com.pockettracker.habits)

An offline habit tracker for Android, live on Google Play. It has no ads, doesn't ask for an account, and keeps your data on your phone.

`Flutter` `Dart` `SQLite` `Riverpod`

<p>
  <img src="./assets/pocket-habit-today.jpg" alt="Pocket Habit Today screen with 3 of 5 habits done" width="150">
  <img src="./assets/pocket-habit-streaks.jpg" alt="Pocket Habit Streaks screen with patches and a calendar" width="150">
</p>

<details>
  <summary>More projects: Klynn Laundry and Stead</summary>

### [Klynn Laundry](https://www.klynnlaundry.com)

A web app where travellers book laundry pickup and delivery. We were a team of 4, and I worked on the database and API, including the security fixes.

`PostgreSQL` `Supabase` `REST API`

### [Stead](https://getstead.vercel.app/)

A prototype I built with friends at a hackathon in Seoul to help older adults avoid scams. It explains the warning signs in a message and can ask a family member to check it.

`Swift` `Supabase`

</details>

## Experience

**Full Stack Developer Intern, UTeM** (Malacca, Jul to Aug 2026)

I built one accreditation system that covers four accreditation bodies, using ASP.NET Razor Pages and SQL Server. It has role-based access control, so users can't get to pages outside their role by typing the URL, and it checks every uploaded file.

<details>
  <summary>Coursework projects</summary>

- Added custom system calls and the EEVDF CPU scheduler to the xv6 kernel (C, RISC-V)
- Wrote a TCP cache server in Python that handles many clients at once, with local and global servers and a login that limits retries
- Trained a CNN image classifier in PyTorch that got 85.73% test accuracy on CIFAR-10
- Worked through buffer overflow challenges on 32-bit Linux programs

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

Right now I'm working on Spenja, a money tracker app in closed testing on Google Play. I'm also building Dainly PDF, an offline-first PDF app, and the next AgentPolicyLab milestone.

I speak Malay, English and Korean.
