<div align="center">

<img src="assets/header.svg" width="100%" alt="Server boot log ending in: Syed Mawahid, DevOps Engineer, AI in production"/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Syed_Mawahid-7df9ff?style=for-the-badge&logo=linkedin&labelColor=161b22)](https://www.linkedin.com/in/syed-mawahid-hussain-ab951b180/)
[![Muster](https://img.shields.io/badge/Muster-pre--deploy_checks-7df9ff?style=for-the-badge&labelColor=161b22)](https://muster.thebotss.com)
[![Followers](https://img.shields.io/github/followers/SMAWAHID?style=for-the-badge&color=7df9ff&labelColor=161b22&logo=github&label=followers)](https://github.com/SMAWAHID?tab=followers)

</div>

<img src="assets/title-whoami.svg" height="40" alt="> whoami"/>

```ts
const syed = {
  role     : "DevOps Engineer at The Botss (since Jan 2026)",
  study    : "CS student, Pakistan",
  dayToDay : ["deploys", "shared production servers", "Docker", "Caddy", "Nginx", "pm2", "AWS"],
  building : ["Muster", "blast-guard", "a Roman Urdu LLM benchmark"],
  believes : "A green deploy means the code shipped, not that the app works.",
};
```

<img src="assets/title-stack.svg" height="40" alt="> systemctl status stack"/>

<img src="assets/stack.svg" width="100%" alt="Stack. Ops: Linux, Docker, Caddy, Nginx, pm2, GitHub Actions, AWS. Code: TypeScript, Python, Node.js, FastAPI, Next.js, React. Data and AI: PostgreSQL, DuckDB, Gemini, Claude, MCP."/>

<img src="assets/title-building.svg" height="40" alt="> now_building"/>

<img src="assets/pipeline.svg" width="100%" alt="Now building: Muster, blast-guard, reboot-doctor, Roman Urdu benchmark"/>

<img src="assets/title-projects.svg" height="40" alt="> ls ./projects"/>

<table>
<tr>
<td width="50%"><a href="https://muster.thebotss.com"><img src="assets/card-muster.svg" width="100%" alt="Muster: checks your real server before traffic moves"/></a></td>
<td width="50%"><a href="https://github.com/SMAWAHID/blast-guard"><img src="assets/card-blast-guard.svg" width="100%" alt="blast-guard: stops coding agents running pm2 kill-class commands"/></a></td>
</tr>
<tr>
<td><a href="https://github.com/SMAWAHID/P2P-Swarm-CN"><img src="assets/card-p2p.svg" width="100%" alt="P2P swarm vs client-server on Mininet"/></a></td>
<td><a href="https://adaptiq-preview.vercel.app"><img src="assets/card-adaptiq.svg" width="100%" alt="AdaptIQ: adaptive analytics UI for an HCI study"/></a></td>
</tr>
<tr>
<td><a href="https://github.com/SMAWAHID/Align-AI"><img src="assets/card-align.svg" width="100%" alt="Align-AI: semantic resume matcher"/></a></td>
<td><a href="https://github.com/SMAWAHID/AI-Devops-Investigator"><img src="assets/card-investigator.svg" width="100%" alt="AI DevOps Investigator"/></a></td>
</tr>
<tr>
<td><a href="https://github.com/SMAWAHID/Swiftdrop"><img src="assets/card-swiftdrop.svg" width="100%" alt="SwiftDrop: last-mile logistics"/></a></td>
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

<img src="assets/title-til.svg" height="40" alt="> cat ~/til"/>

<!-- til starts -->
- [`trap ... EXIT` in a pasted block fires at logout, not at the end of the block](https://github.com/SMAWAHID/til/blob/main/bash/trap-exit-fires-at-logout-in-ssh.md) <sub>2026-12-21</sub>
- [Check file access as the user that will use it](https://github.com/SMAWAHID/til/blob/main/linux/check-file-access-as-the-owning-user.md) <sub>2026-12-21</sub>
- [Stop `apt-get install` from restarting services on its own](https://github.com/SMAWAHID/til/blob/main/linux/needrestart-list-only.md) <sub>2026-12-21</sub>
- [Pick a UID nothing uses when adding a service user](https://github.com/SMAWAHID/til/blob/main/linux/pick-an-unused-uid-for-new-service-users.md) <sub>2026-12-21</sub>
- [`pm2 save` can drop other people's apps](https://github.com/SMAWAHID/til/blob/main/pm2/pm2-save-can-drop-other-apps.md) <sub>2026-12-21</sub>
<!-- til ends -->

More in [SMAWAHID/til](https://github.com/SMAWAHID/til).

<img src="assets/title-activity.svg" height="40" alt="> git log --graph"/>

<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/output/github-contribution-grid-snake-dark.svg"/>
<source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/output/github-contribution-grid-snake.svg"/>
<img alt="Contribution snake animation" src="https://raw.githubusercontent.com/SMAWAHID/SMAWAHID/output/github-contribution-grid-snake.svg"/>
</picture>

<img src="assets/title-contact.svg" height="40" alt="> ssh syed@connect"/>

Open to DevOps and AI infrastructure work, and to collaborators on the open-source tools. The fastest way to reach me is [LinkedIn](https://www.linkedin.com/in/syed-mawahid-hussain-ab951b180/).

<img src="assets/footer.svg" width="100%" alt="exit. Connection closed. Thanks for reading."/>
