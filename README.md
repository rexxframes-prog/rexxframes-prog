<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Alejandro Rey. I build secure AI systems for real businesses, and teach people to build them the right way." width="100%">
</picture>

I run **[Rex Frames](https://rexframes.net)**. I design, secure and ship AI systems that businesses run every day: on AWS, with real data, under real rules. Most of that work is private, so this page shows how I build it.

<p>
<img src="https://img.shields.io/badge/AWS-232F3E?style=flat&logo=amazonwebservices&logoColor=white" alt="AWS">
<img src="https://img.shields.io/badge/HIPAA-workloads-3ecf8e?style=flat" alt="HIPAA workloads">
<img src="https://img.shields.io/badge/Claude-D97757?style=flat&logo=anthropic&logoColor=white" alt="Claude">
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white" alt="PostgreSQL">
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white" alt="Docker">
<img src="https://img.shields.io/badge/Linux-FCC624?style=flat&logo=linux&logoColor=black" alt="Linux">
</p>

### 🔐 Flagship (private): a clinic operating system on AWS

The system a health clinic runs on every day: patient portal, records, texting, billing sync, reports and AI workers. It handles **real patient data**, so it is built to HIPAA rules from the ground up.

| Layer | How it's built |
|---|---|
| ☁️ **Cloud** | AWS: EC2, S3, SES + SNS for email and SMS, all covered by a signed AWS BAA (HIPAA business associate agreement) |
| 🗄️ **Data** | Self-hosted Postgres (Supabase OSS) in Docker behind a TLS reverse proxy. Row-level security on patient tables. Every change goes through a versioned migration |
| 🧠 **AI** | Claude through **AWS Bedrock** under the BAA, able to run across several AWS regions so one region's outage doesn't stop the clinic. Patient details are stripped before a prompt is sent, and **no AI in paths that must be exact** (money, doses, records) |
| 🎙️ **AI scribe** | Turns telehealth visit recordings into draft visit notes for the provider. It only runs on BAA-covered video accounts and behind a per-clinic on/off switch |
| 🔒 **Encryption** | TLS in transit. AES-256 at rest on the disks and on versioned S3 storage |
| 🔑 **Access** | Least-privilege IAM: the server uses an instance role with no keys on disk, and backups can write but never read. MFA on the cloud account |
| 🧾 **Audit** | CloudTrail on the AWS account, plus an audit trail inside the app for who changed what, and when |
| 🤝 **Vendors** | Every vendor that touches patient data has signed a BAA, or it doesn't get the data. One popular email provider was turned down for exactly that reason |
| 💾 **Backups** | Nightly database dumps to S3. A backup only counted once a full restore test passed |

<sub>89 routes · 233 database migrations · 47 edge functions · in production since July 2026</sub>

### 🛰️ Open source: [Home Radar](https://github.com/rexxframes-prog/home-radar)

**Motion detection with the WiFi you already have.** It reads the signal between your router and a Mac and turns it into a motion sensor, an alarm that arms itself when everyone leaves, and a live 3D map of the house. No cameras, no cloud. Built on WiFi signal strength, Bluetooth LE scanning and ARP presence detection.

<a href="https://github.com/rexxframes-prog/home-radar"><img src="assets/home-radar.webp" alt="Home Radar: a holographic 3D map of a home with WiFi signal flowing from router to Mac" width="100%"></a>

### 🏗️ Open source: [Trailer Rebuild Model](https://github.com/rexxframes-prog/trailer-rebuild-3d)

**An interactive 3D model of a single-wide mobile home, for learning a gut rebuild.** Turn layers on and off to see the framing, water lines, drains, ducts and wiring, tap any part for its size and price, follow one circuit from the breaker to every outlet, or walk inside at eye height. **[Open the live model](https://rexxframes-prog.github.io/trailer-rebuild-3d/)**

<a href="https://rexxframes-prog.github.io/trailer-rebuild-3d/"><img src="https://raw.githubusercontent.com/rexxframes-prog/trailer-rebuild-3d/main/docs/screenshot.png" alt="3D model of a 14x60 single-wide with framing, water lines, ducts and wiring visible" width="100%"></a>

### 🧭 How I build: the rules I don't break

1. **Code first, AI second.** If a rule can be written as code, it's code. It's cheaper, testable and right every time. AI is for the parts that need judgment.
2. **Sensitive data never touches git.** GitHub signs no BAA, private repo or not. Ignore rules get checked after every folder move.
3. **Limit how far one mistake can spread.** Every client gets its own projects, secrets and data. One leak or bad deploy can't reach the next client.
4. **Least privilege, always.** Roles instead of keys, and write-only where reading isn't needed.
5. **Agents recommend, humans approve.** AI agents that touch money or live data stop for a human, with hard caps on what they can change.
6. **Never debug in production.** Test locally, batch the changes, deploy once, then verify on the real server.
7. **A backup you haven't restored isn't a backup.**

### 🛡️ What I check in a security review

| Area | The question |
|---|---|
| 🗄️ **Database roles** | Can the public (anonymous) role do more than read what it should? Lock down the default grants table by table |
| 🪝 **Webhooks** | Is every incoming webhook's signature checked, or can anyone post fake events? |
| 💳 **Payments** | Can two requests at the same moment charge a card twice? Make charges idempotent |
| 🔑 **Secrets** | Do API keys ever reach the browser? They belong server-side, behind a function |
| 🔁 **Sensitive actions** | Does changing billing or exporting records ask the user to sign in again? |
| 🤝 **Vendors** | Does every service that sees sensitive data have a signed agreement covering it? |
| ✉️ **Email & DNS** | Are SPF, DKIM and DMARC set up, and is every service allowed to send as your domain one you know about? |

### 📚 What I teach

How to build with AI **the right way**, not just how to prompt it:

| Topic | What you learn |
|---|---|
| 🤖 **AI & Claude Code** | Building real software with AI, from first terminal to production |
| ⚖️ **When *not* to use AI** | Picking code, automation or AI for each job, by cost, risk and accuracy |
| 🔐 **Security & HIPAA** | Secrets, least privilege, audit trails, handling sensitive data |
| ☁️ **AWS** | Hosting, storage, email, IAM and Bedrock, without leaving the doors open |
| 🗂️ **GitHub & folder structure** | Version control, branches, pull requests, and projects you can still navigate a year later |
| 🕹️ **AI agents** | Scheduled agents, tools and MCP servers, and the guardrails that keep them safe |
| 🔌 **APIs & networks** | REST, webhooks, DNS, email authentication (SPF, DKIM, DMARC), and how data actually moves |

Start here: **[Claude From Zero](https://rexframes.net/resources/claude-from-zero)**, a free path from "I've never opened a terminal" to shipping real things.

### 🧰 Stack

| Area | Tools |
|---|---|
| ☁️ **Cloud & infra** | `AWS EC2` · `S3` · `SES` · `SNS` · `Bedrock` · `IAM` · `CloudTrail` · `Docker` · `Coolify` · `Traefik` · `nginx` · `Linux` · `Vercel` · `Netlify` · `GitHub Actions` |
| 🗄️ **Data** | `PostgreSQL` · `Supabase` · `Row-level security` · `migrations` |
| 🧩 **App** | `TypeScript` · `React` · `Next.js` · `Vite` · `Deno` · `Python` · `Swift` · `three.js` |
| 🧠 **AI** | `Claude` · `Claude Code` · `AWS Bedrock` · `MCP servers` · `scheduled agents` |
| 🔐 **Security** | `HIPAA` · `BAAs` · `least-privilege IAM` · `audit trails` · `SPF / DKIM / DMARC` |

<sub>📫 [rexframes.net](https://rexframes.net)</sub>
