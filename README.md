<div align="center">

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/header-light.svg"/><img src="assets/header.svg" width="100%" alt="Server boot log ending in: Syed Mawahid, DevOps Engineer, AI in production"/></picture>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Syed_Mawahid-7df9ff?style=for-the-badge&logo=linkedin&labelColor=161b22)](https://www.linkedin.com/in/syed-mawahid-hussain-ab951b180/)
[![Website](https://img.shields.io/badge/Website-mawahid.vercel.app-7df9ff?style=for-the-badge&labelColor=161b22)](https://mawahid.vercel.app)
[![Muster](https://img.shields.io/badge/Muster-pre--deploy_checks-7df9ff?style=for-the-badge&labelColor=161b22)](https://muster.thebotss.com)
[![Followers](https://img.shields.io/github/followers/SMAWAHID?style=for-the-badge&color=7df9ff&labelColor=161b22&logo=github&label=followers)](https://github.com/SMAWAHID?tab=followers)

</div>

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-whoami-light.svg"/><img src="assets/title-whoami.svg" height="40" alt="> whoami"/></picture>

```ts
const syed = {
  role     : "DevOps Engineer at The Botss (since Jan 2026)",
  study    : "CS student, Pakistan",
  dayToDay : ["deploys", "shared production servers", "Docker", "Caddy", "Nginx", "pm2", "AWS"],
  building : ["Muster", "blast-guard", "a Roman Urdu LLM benchmark"],
  believes : "A green deploy means the code shipped, not that the app works.",
};
```

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-stack-light.svg"/><img src="assets/title-stack.svg" height="40" alt="> systemctl status stack"/></picture>

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/stack-light.svg"/><img src="assets/stack.svg" width="100%" alt="Stack. Ops: Linux, Docker, Caddy, Nginx, pm2, GitHub Actions, AWS. Code: TypeScript, Python, Node.js, FastAPI, Next.js, React. Data and AI: PostgreSQL, DuckDB, Gemini, Claude, MCP."/></picture>

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-building-light.svg"/><img src="assets/title-building.svg" height="40" alt="> now_building"/></picture>

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/pipeline-light.svg"/><img src="assets/pipeline.svg" width="100%" alt="Now building: Muster, blast-guard, reboot-doctor, Roman Urdu benchmark"/></picture>

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-projects-light.svg"/><img src="assets/title-projects.svg" height="40" alt="> ls ./projects"/></picture>

<table>
<tr>
<td width="50%"><a href="https://muster.thebotss.com"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/card-muster-light.svg"/><img src="assets/card-muster.svg" width="100%" alt="Muster: checks your real server before traffic moves"/></picture></a></td>
<td width="50%"><a href="https://github.com/SMAWAHID/blast-guard"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/card-blast-guard-light.svg"/><img src="assets/card-blast-guard.svg" width="100%" alt="blast-guard: stops coding agents running pm2 kill-class commands"/></picture></a></td>
</tr>
<tr>
<td><a href="https://github.com/SMAWAHID/P2P-Swarm-CN"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/card-p2p-light.svg"/><img src="assets/card-p2p.svg" width="100%" alt="P2P swarm vs client-server on Mininet"/></picture></a></td>
<td><a href="https://adaptiq-preview.vercel.app"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/card-adaptiq-light.svg"/><img src="assets/card-adaptiq.svg" width="100%" alt="AdaptIQ: adaptive analytics UI for an HCI study"/></picture></a></td>
</tr>
<tr>
<td><a href="https://github.com/SMAWAHID/Align-AI"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/card-align-light.svg"/><img src="assets/card-align.svg" width="100%" alt="Align-AI: semantic resume matcher"/></picture></a></td>
<td><a href="https://github.com/SMAWAHID/AI-Devops-Investigator"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/card-investigator-light.svg"/><img src="assets/card-investigator.svg" width="100%" alt="AI DevOps Investigator"/></picture></a></td>
</tr>
<tr>
<td><a href="https://github.com/SMAWAHID/Swiftdrop"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/card-swiftdrop-light.svg"/><img src="assets/card-swiftdrop.svg" width="100%" alt="SwiftDrop: last-mile logistics"/></picture></a></td>
<td></td>
</tr>
</table>

<details>
<summary><b>Muster</b>: pre-deploy checks on the real server</summary>

A small agent runs on the server you are deploying to and checks what CI can't: can that host reach the database, is every env key set (names only, never values), are migrations at head. It fixes only things from a short list you turned on, and only after you approve. [muster.thebotss.com](https://muster.thebotss.com)
</details>

<details>
<summary><b>blast-guard</b>: a seatbelt for coding agents on shared servers</summary>

Rates each shell command allow / ask / deny by blast radius and suggests a narrower one (`pm2 stop all` becomes `pm2 stop <name>`). Hooks into Claude Code and Cursor. No account, no network, no config. **TypeScript**
</details>

<details>
<summary><b>P2P Swarm vs Client-Server</b>: Computer Networks project</summary>

BitTorrent-style distribution in Python: HTTP tracker, a custom binary peer protocol over TCP, SHA-256 per 256 KiB piece, rarest-first with endgame mode. Compared with a client-server baseline on a Mininet topology with two routers and `tc` shaping, plotted against the Kurose & Ross lower bounds. Includes pcaps and a Wireshark Lua dissector. **Python · Mininet · Flask**
</details>

<details>
<summary><b>AdaptIQ</b>: HCI study prototype</summary>

The participant types a goal, an LLM picks which widgets answer it (never the numbers), and DuckDB computes every number. A Wizard-of-Oz console fires adaptations while a cognitive load index is logged. [Live prototype](https://adaptiq-preview.vercel.app). **Python · DuckDB · Gemini**
</details>

<details>
<summary><b>Align-AI</b>, <b>AI DevOps Investigator</b>, <b>SwiftDrop</b></summary>

- **Align-AI**: resume to job description matching with Gemini embeddings, hybrid scoring and ATS resume generation. Next.js 15 · FastAPI
- **AI DevOps Investigator**: Next.js frontend, agent service and MCP server that investigate 500s, crashes, slow queries and failed deploys. TypeScript · Claude API
- **SwiftDrop**: logistics platform on a 3NF PostgreSQL schema with PL/pgSQL triggers and `SELECT FOR UPDATE NOWAIT` locking. FastAPI · React
</details>

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-writing-light.svg"/><img src="assets/title-writing.svg" height="40" alt="> curl ~/writing/rss.xml"/></picture>

<!-- writing starts -->
- [Training on EC2 Spot: what the two-minute warning means for checkpoints](https://mawahid.vercel.app/writing/training-on-ec2-spot-what-the-two-minute-warning-means-for-checkpoints) <sub>2026-12-17</sub>
- [False sharing: when two threads fight over variables they don't share](https://mawahid.vercel.app/writing/false-sharing-when-two-threads-fight-over-variables-they-dont-share) <sub>2026-12-15</sub>
- [When the ORM hides the one thing you need: an audit trigger in PostgreSQL](https://mawahid.vercel.app/writing/when-the-orm-hides-the-one-thing-you-need-an-audit-trigger-in-postgres) <sub>2026-12-13</sub>
- <sub>[all writing →](https://mawahid.vercel.app/writing) · [RSS](https://mawahid.vercel.app/writing/rss.xml)</sub>
<!-- writing ends -->

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-til-light.svg"/><img src="assets/title-til.svg" height="40" alt="> cat ~/til"/></picture>

<!-- til starts -->
- [`trap ... EXIT` in a pasted block fires at logout, not at the end of the block](https://github.com/SMAWAHID/til/blob/main/bash/trap-exit-fires-at-logout-in-ssh.md) <sub>2026-12-21</sub>
- [Check file access as the user that will use it](https://github.com/SMAWAHID/til/blob/main/linux/check-file-access-as-the-owning-user.md) <sub>2026-12-21</sub>
- [Stop `apt-get install` from restarting services on its own](https://github.com/SMAWAHID/til/blob/main/linux/needrestart-list-only.md) <sub>2026-12-21</sub>
- [Pick a UID nothing uses when adding a service user](https://github.com/SMAWAHID/til/blob/main/linux/pick-an-unused-uid-for-new-service-users.md) <sub>2026-12-21</sub>
- [`pm2 save` can drop other people's apps](https://github.com/SMAWAHID/til/blob/main/pm2/pm2-save-can-drop-other-apps.md) <sub>2026-12-21</sub>
<!-- til ends -->

More in [SMAWAHID/til](https://github.com/SMAWAHID/til).

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-activity-light.svg"/><img src="assets/title-activity.svg" height="40" alt="> git log --graph"/></picture>

<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/output/github-contribution-grid-snake-dark.svg"/>
<source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/output/github-contribution-grid-snake.svg"/>
<img alt="Contribution snake animation" src="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/output/github-contribution-grid-snake.svg"/>
</picture>

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/title-contact-light.svg"/><img src="assets/title-contact.svg" height="40" alt="> ssh syed@connect"/></picture>

Open to DevOps and AI infrastructure work, and to collaborators on the open-source tools. More on [my website](https://mawahid.vercel.app). The fastest way to reach me is [LinkedIn](https://www.linkedin.com/in/syed-mawahid-hussain-ab951b180/).

<picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/main/assets/footer-light.svg"/><img src="assets/footer.svg" width="100%" alt="exit. Connection closed. Thanks for reading."/></picture>
