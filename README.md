<!--
  Keep exactly one LAST_UPDATED start marker and one end marker, each alone on its own line:
  a workflow rewrites what sits between them. If a figure changes, update its alt text and the list below it.
-->

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig1-attack-surface-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/fig1-attack-surface-light.svg" />
  <img src="./assets/fig1-attack-surface-dark.svg" width="100%" alt="Fig. 1. The attack surface. Jihad Daab, cybersecurity engineer and PhD student in AI and cybersecurity. Application security, vulnerability management, security engineering. I find it, fix it, then prove it is fixed. A wireframe terrain: a fixed scan, in blue, sweeps every row in order, while a red path picks its own stops and climbs to one peak marked 'Anomalous enough to need a human?' Research question: can a learned policy choose what to try next? Hands-on: 3+ years. Open to: remote, hybrid, relocation. Certified: EC-Council CCT, Qualys ×4. Languages: Arabic, English, French. Schematic of a research question, not a measured result." />
</picture>
</p>

<h1 align="center">Jihad Daab</h1>

<p align="center">
  <b>I find it, fix it, then prove it is fixed.</b>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/jihad-daab">LinkedIn</a>&nbsp;·
  <a href="https://www.credly.com/users/jihad-d">Credly&nbsp;(verified&nbsp;certifications)</a>&nbsp;·
  <a href="#projects">Projects</a>
</p>

<p align="center">
  <a href="#offence-and-defence">Offence&nbsp;and&nbsp;defence</a>&nbsp;·
  <a href="#find-fix-verify">Find,&nbsp;fix,&nbsp;verify</a>&nbsp;·
  <a href="#certifications-and-education">Certifications</a>&nbsp;·
  <a href="#the-stack-i-build-on">Stack</a>&nbsp;·
  <a href="#pipeline-and-cloud">Pipeline</a>&nbsp;·
  <a href="#phd-research">Research</a>
</p>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/contrib-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/contrib-light.svg" />
  <img src="./assets/contrib-dark.svg" width="100%" alt="My GitHub contributions over the last year, one square per day and one column per week: the fuller the blue, the more contributions that day. Corner brackets mark the most recent day. The chart is refreshed daily; the exact figures are in GitHub's own contribution chart further down the page." />
</picture>
</p>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/console-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/console-light.svg" />
  <img src="./assets/console-dark.svg" width="100%" alt="A terminal session whose last command is typed and answered line by line. $ cat role: cybersecurity engineer, security lead and auditor. $ cat focus: application security, vulnerability management, security engineering. $ ./work --find --fix --verify: [find] audit the application, rank findings by risk; [fix] fix with the developers, in code and configuration; [verify] retest: prove it is fixed. Beside it, a slice of the attack surface from Fig. 1: a scan finds its one red peak, the fix takes it down to a dashed outline marked 'before', and a second scan leaves a green check marked 'after'." />
</picture>
</p>

## Abstract

I have been security lead and auditor on production-facing web projects since 2023. I audit the
application, rank what I find by risk, fix it with the developers in code and configuration, then
retest it. The work spans offence, defence and the build pipeline. The
[repositories below](#projects) are labs, reference code and methodology notes that show how I
approach it.

I am also a PhD student in artificial intelligence and cybersecurity. I am studying
whether a reinforcement-learning agent can run end-to-end security testing better than a fixed scan
policy.

| At&nbsp;a&nbsp;glance | |
|:---|:---|
| **Role** | Cybersecurity engineer, security lead and auditor |
| **Focus** | Application security, vulnerability management, security engineering |
| **Certified** | EC-Council Certified Cybersecurity Technician (CCT); Qualys VMDR, Patch Management, CSAM and WAS; Google Cybersecurity; IBM Cybersecurity Fundamentals ([full list](#certifications-and-education)) |
| **Target&nbsp;roles** | Cybersecurity / Security Engineer, Application / Product Security, Vulnerability Management, SOC Analyst, Offensive Security, DevSecOps / Security Automation |
| **Open to** | Remote, hybrid or relocation |
| **Languages** | Arabic (native), English (fluent), French (fluent) |

## Projects

### Working code, with tests

| Repository | What is inside |
|:---|:---|
| **[detection-rules-attack-mapped](https://github.com/erfzrezr/detection-rules-attack-mapped)** | 16 Sigma detections mapped to MITRE ATT&CK, seven with a Wazuh version, each tested on events it must and must not match. The events are synthetic, so tune the rules before use. |
| **[devsecops-pipeline-reference](https://github.com/erfzrezr/devsecops-pipeline-reference)** | GitHub Actions security pipeline around a small Flask API: Semgrep, Gitleaks, dependency audit, Trivy, OWASP ZAP baseline scan. SonarQube, Snyk and the GitLab file have not been run, and the Terraform has never been applied. |
| **[pysec-toolkit](https://github.com/erfzrezr/pysec-toolkit)** | Python command-line tool for HTTP security headers, TLS, CVSS v3.1 base scores and JWTs, with no runtime dependencies. Quick checks, not a scanner. |
| **[web-anomaly-lab](https://github.com/erfzrezr/web-anomaly-lab)** | Deliberately vulnerable web app, labelled synthetic traffic and an unsupervised anomaly detector. The main model misses half of the attacks. It is a small lab, not my PhD research. |

### Methodology and design records

- **[web-app-pentest-methodology](https://github.com/erfzrezr/web-app-pentest-methodology)**: an assessment kit aligned with OWASP WSTG v4.2, with a checklist across the 12 test categories, an OWASP Top 10 2021 mapping, CVSS v3.1 scoring and a report structure.
- **[ai-security-testing-platform](https://github.com/erfzrezr/ai-security-testing-platform)**: the PhD research direction, with the research question, the intended approach and the open questions. There is no runnable system.
- **[soc-home-lab](https://github.com/erfzrezr/soc-home-lab)**: reference notes on running a virtual SOC, alongside the one I run (Wazuh, Splunk, Suricata), covering data flow, nine MITRE ATT&CK techniques worth detecting and the incident-response phases. No configuration files or rules are published there.
- **[thm-haunting-writeup](https://github.com/erfzrezr/thm-haunting-writeup)**: the method I used on the TryHackMe room "Haunting", from recon to privilege escalation. No flags or spoilers.

## Offence and defence

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig2-offence-defence-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/fig2-offence-defence-light.svg" />
  <img src="./assets/fig2-offence-defence-dark.svg" width="100%" alt="Fig. 2. Offence above the line, defence below it. A red event crosses the offensive phases to a peak; a blue sensor under each phase reports it to the SIEM, and a response goes back until the event is contained. Above, in red, by phase. Discover: Nmap, Nuclei, Masscan, Gobuster, Nikto. Intercept: Burp Suite, OWASP ZAP, ffuf, Wireshark, tcpdump, Bettercap. Instrument: Frida, Ghidra, MobSF, apk-mitm, jadx, apktool, Objection. Exploit: Metasploit, SQLMap, XSStrike, RouterSploit, Scapy, Aircrack-ng. Escalate: Hashcat, John the Ripper, Hydra, privilege escalation. Move: BloodHound, Mimikatz, Impacket, NetExec, Responder. Below, in blue, by stage. Perimeter: Suricata, firewalls, Snort, Zeek. Host: Wazuh, Sysmon, log analysis. SIEM: Splunk, Elastic / ELK, Sigma, SIEM monitoring. Hunt: threat hunting, YARA, MISP, event analysis. Respond: incident response, TheHive, Cortex, Velociraptor, Volatility, Autopsy. Attack lab: Kali Linux, TryHackMe, CTF labs. Defence lab: virtual SOC with SIEM, IDS, simulated attacks." />
</picture>
</p>

I map the target with Nmap, then test the application for SQL injection, XSS and authentication
weaknesses with Burp Suite and OWASP ZAP. On the defensive side I monitor for security events, hunt
for threats, and have revised incident-response procedures and hardened configurations.

| Offensive | Tools |
|:---|:---|
| **Discovery and web testing** | Nmap, Masscan, Nuclei, Nikto, Gobuster, ffuf, Burp Suite, OWASP ZAP, SQLMap, XSStrike |
| **Exploitation and passwords** | Metasploit, RouterSploit, Hashcat, John the Ripper, Hydra, Linux privilege escalation |
| **Active Directory** | BloodHound, Impacket, Mimikatz, NetExec (CrackMapExec), Responder |
| **Mobile and reverse engineering** | Frida (with frida-server), Objection, MobSF, apk-mitm, jadx, apktool, Ghidra |
| **Wireless and network** | Aircrack-ng, Bettercap, Wireshark, tcpdump, Scapy |
| **Attack lab** | Kali Linux, TryHackMe / CTF labs |

| Defensive | Tools |
|:---|:---|
| **Detection engineering** | Wazuh, Splunk, Elastic / ELK, Suricata, Snort, Zeek, Sysmon, Sigma, YARA |
| **Monitoring and response** | SIEM monitoring, intrusion detection (IDS), log analysis, threat hunting, security-event analysis, incident response, firewall concepts |
| **DFIR and threat intelligence** | Volatility, Autopsy, Velociraptor, TheHive, MISP, Cortex |

## Find, fix, verify

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig3-closed-loop-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/fig3-closed-loop-light.svg" />
  <img src="./assets/fig3-closed-loop-dark.svg" width="100%" alt="Fig. 3. Find, fix, verify. An eight-stop loop around the peak from Fig. 1. Find: scope, discover (OWASP WSTG), validate (SQL injection, XSS, authentication). Fix: assess risk (CVSS v3.1), report, remediate (Secure SDLC, DevSecOps). Verify: retest (patch validation), close (residual-risk review). A red arm runs from retest back to remediate, labelled 'fix did not hold'. A red finding travels the loop: the first patch fails its retest and goes back along the red arm, the second holds, and the finding closes in green." />
</picture>
</p>

A finding stays open until the retest passes. If the fix did not hold, it goes back to remediation.
I own the work from the finding to the retest, write the code fix myself or with the developers, and
script the steps that repeat.

- **Testing:** web app security testing, authentication testing, SQL injection, XSS, security reviews
- **Fixing:** remediation validation, Secure SDLC, DevSecOps, application hardening

<details>
<summary>The four workflows, step by step</summary>

- **Security assessment:** scope → discover → validate → assess risk → report → remediate → retest → close
- **Application security:** reconnaissance → enumeration → manual/automated testing → exploit validation → evidence → remediation guidance → retest
- **Vulnerability lifecycle:** asset context → detection → prioritisation → remediation tracking → patch validation → residual-risk review
- **Incident:** monitoring → triage → investigation → containment → remediation → validation → lessons learned

</details>

## Certifications and education

My verified badges are on [Credly](https://www.credly.com/users/jihad-d).

| Area | Certification or training |
|:---|:---|
| Vulnerability management | Qualys Vulnerability Management, Detection and Response (VMDR)<br>Qualys Patch Management<br>Qualys Cybersecurity Asset Management (CSAM)<br>Qualys Web Application Scanning (WAS) |
| Cybersecurity | EC-Council Certified Cybersecurity Technician (CCT)<br>Google Cybersecurity Professional Certificate (Coursera)<br>IBM Cybersecurity Fundamentals<br>Microsoft / LinkedIn Cybersecurity |
| Artificial intelligence | IBM Artificial Intelligence Analyst |
| English | TEFL English, 120-hour course, Distinction (2026) |

**Education**

- PhD student, Artificial Intelligence & Cybersecurity (in progress)
- Engineer's Degree, Computer Engineering
- Higher Technician diploma, Information Systems Development
- Baccalaureate, Electrical Sciences & Technologies

## Vulnerability management

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig4-vulnerability-contours-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/fig4-vulnerability-contours-light.svg" />
  <img src="./assets/fig4-vulnerability-contours-dark.svg" width="100%" alt="Fig. 4. Vulnerability management, seen from above. The surface as contour lines under a turning blue radar beam: Qualys CSAM at the boundary, VMDR on the contours, WAS on the web-facing hill, Patch Management at the peak. A dashed ring marks residual risk after patch validation: the peak sinks to it as the fix goes in, and the ring turns green when a second pass shows that the fix held. Side scale: CVSS v3.1, low to critical, with a marker on the finding until the fix is confirmed. Assessed against: NIST CSF, NIST RMF, OWASP Top 10, OWASP WSTG, MITRE ATT&amp;CK. Lifecycle: asset context, detection, prioritisation, remediation tracking, patch validation, residual-risk review. Schematic, not measured." />
</picture>
</p>

I cover the full lifecycle, from discovery and asset context through patch validation to the review of
whatever risk is left. I am certified in the four Qualys products below.

- **Platform:** Qualys VMDR, Qualys Patch Management, Qualys CSAM, Qualys WAS
- **Practice:** asset inventory, risk-based prioritisation, remediation tracking, patch validation, vulnerability lifecycle
- **Frameworks and standards:** NIST CSF, NIST RMF, OWASP Top 10, OWASP WSTG, MITRE ATT&CK, CVSS v3.1, security controls, compliance-oriented assessments

## The stack I build on

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig5-stack-core-sample-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/fig5-stack-core-sample-light.svg" />
  <img src="./assets/fig5-stack-core-sample-dark.svg" width="100%" alt="Fig. 5. The stack I build on, and where it breaks. A core sample in five layers. Browser: HTML5, CSS3, Tailwind CSS, JavaScript, TypeScript, React, Next.js, Vue, Angular. Views: Twig, JSP. Application: PHP with Symfony, Laravel; Java with Spring Boot; Python with Django, Flask, FastAPI; Node.js with Express; C# / .NET; Go. Data: SQL, MySQL, PostgreSQL, MongoDB, Redis, JDBC. Host: Linux, Ubuntu, Kali Linux, Windows, Nginx, Apache, Docker. Red probes go down one after another, each stopped at a blue ring in the layer that must reject it: XSS (escape the output), broken authentication (check every login), SQL injection (bind the parameters). Automation line, in blue, beside the core: Selenium, BeautifulSoup, REST APIs, Python, Bash, PowerShell. Used at every depth: Git, C / C++, Merise / UML." />
</picture>
</p>

I write software as well as test it, so I can fix a finding in the code instead of only reporting it.
I also write Python automation and security tooling, and I designed and built an AI customer-support
chatbot that cut support response time by 30%.

- **Languages:** Python, JavaScript, TypeScript, PHP, Java, Go, C / C++, C# / .NET, SQL, Bash, PowerShell
- **Frontend:** HTML5, CSS3, Tailwind CSS, React, Next.js, Vue, Angular, Twig, JSP
- **Backend:** Symfony, Laravel, Spring Boot, Node.js, Express, Django, Flask, FastAPI
- **Data and servers:** MySQL, PostgreSQL, MongoDB, Redis, JDBC, Nginx, Apache
- **Automation:** REST APIs, Selenium, BeautifulSoup, scripting, data processing
- **Practice:** Git, Docker, Merise / UML, full-stack development
- **Systems and platforms:** Linux, Kali Linux, Ubuntu, Windows, virtualised security labs, networking fundamentals

## Pipeline and cloud

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig6-pipeline-cloud-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/fig6-pipeline-cloud-light.svg" />
  <img src="./assets/fig6-pipeline-cloud-dark.svg" width="100%" alt="Fig. 6. From commit to cloud, checked at every step. A ground line with five stops: Code, Build, Provision, Run, Watch. Above it, what ships the code. Code: Git. Build: GitHub Actions, GitLab CI. Provision: Terraform, Ansible. Run: Docker, Kubernetes, AWS, Azure. Below it, in blue, what checks the code. Code: Semgrep, SonarQube, Gitleaks. Build: Snyk, Trivy. Run: OWASP ZAP baseline scan. Watch: Falco, runtime detection. Commits flow along the line, blue up to a gate after Build and green after it. A red finding enters at Code and is held at the gate, so it never reaches Run. Run and Watch are marked green, passed. At the right end the cloud is a low terrain; a dashed red peak shows what would have grown without the gate. Practice: Secure SDLC, DevSecOps, OWASP ZAP baseline in the pipeline." />
</picture>
</p>

This is the ground line from Fig. 2, drawn as a delivery pipeline. What ships the code stands above it
and what checks the code hangs below. A finding that fails the build stops at the gate, so it never
reaches the running system.

- **DevSecOps pipeline:** GitHub Actions, GitLab CI, Semgrep, SonarQube, Snyk, Gitleaks, OWASP ZAP baseline scan
- **Infrastructure as code:** Terraform, Ansible
- **Containers:** Docker, Kubernetes, Trivy (image and configuration scanning), Falco (runtime detection)
- **Cloud:** AWS, Azure

## PhD research

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig7-research-loop-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/fig7-research-loop-light.svg" />
  <img src="./assets/fig7-research-loop-dark.svg" width="100%" alt="Fig. 7. The research question, as a loop. The red path of Fig. 1, unrolled and closed, with one dot, the agent, stopping at each stage. Observe: embeddings, TF-IDF, PCA. Group: K-Means, FAISS. Decide: reinforcement learning. Flag, on the peak: anomaly detection. The path then turns blue and dashed, below the surface, to validate the patch: does the fix address the weakness, or only change the response? Then back to Observe. In the middle: can a learned policy test better than a fixed scan? A blue sweep across the ground stands for that scan. Bench: Python, PyTorch, TensorFlow, scikit-learn, Jupyter, LLM integration. Status: research direction and evaluation protocol. No implementation or results published." />
</picture>
</p>

The agent has to decide what to try next, in what order, and when a response is anomalous enough to
deserve a human's attention. The baseline is a fixed scan policy.

The second question is automated patch validation: does a fix address the weakness, or does it only
change the behaviour a tester can see?

**Status:** research direction. I am framing the problem and designing the evaluation protocol. I have
not published an implementation or any benchmark numbers.

AI and machine learning I work with:

- **Methods:** machine learning, reinforcement learning, anomaly detection, TF-IDF, PCA, K-Means, embeddings, FAISS
- **Tools:** Python, PyTorch, TensorFlow, scikit-learn, Jupyter, LLM integration

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/colophon-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/colophon-light.svg" />
  <img src="./assets/colophon-dark.svg" width="100%" alt="The ground line from the figures above, now flat. A blue scan passes one small square stop, which lights green, and a console line reads: no anomaly, all quiet. Signed erfzrezr." />
</picture>
</p>

<sub>No trackers, no third-party widgets.</sub>

<!-- LAST_UPDATED:START -->
<sub>Last updated: 2026-12-30</sub>
<!-- LAST_UPDATED:END -->
