<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./portrait.png">
  <source media="(max-width: 640px)" srcset="./story/mobile.webp">
  <img src="./story/profile.webp" width="100%" alt="Jérémie Nunez. An ASCII portrait unfolds into four still lifes about building voice agents, software systems and computer vision tools. The full text follows the project links.">
</picture>

<p align="center"><a href="https://github.com/jeremienunez/advanced-voice-agents-SDK#voice-agent-studio"><strong>Voice Agent SDK</strong></a> &nbsp;·&nbsp; <a href="https://github.com/jeremienunez/vo-ip-agent-conversationnel"><strong>VoIP</strong></a> &nbsp;·&nbsp; <a href="https://github.com/jeremienunez/vision-lab#prove-the-whole-flow"><strong>PerceptionLab</strong></a></p>

<details>
<summary><strong>Read at your own pace</strong></summary>

## Jérémie Nunez

I build **voice agents**, **phone systems** and tools for training **computer vision models**.

### `00:14` From idea to system

> I am fascinated by the moment where an idea becomes a system — where abstract thinking turns into something useful, scalable, and alive.

### `00:34` AI & reasoning

I am deeply interested in how intelligent systems can help people think better, build faster, and interact with technology in more natural ways.

I like exploring how AI systems can reason, assist, automate, explain, and collaborate with humans.

**Three questions I keep asking**

- How do people make decisions?
- How can software reduce cognitive load?
- How can AI help humans think more clearly?

### `01:00` Architecture & ML

**Good architecture feels almost invisible.** When it is done well, the product feels simple, even if the system behind it is complex.

I am interested in machine learning as a bridge between data, behavior, and intelligence.

### `01:20` Voice interfaces

I am interested in voice interfaces, conversational agents, and systems that feel closer to human interaction.

I am drawn to tools that **multiply what a person can do**. They save time, clarify decisions, and turn knowledge into action.

## Selected projects

| Project | Try it |
| :--- | :--- |
| [**Voice Agent SDK**](https://github.com/jeremienunez/advanced-voice-agents-SDK#voice-agent-studio)<br>*Alpha* | Review tool calls in a live transcript and approve pending actions. |
| [**VoIP platform**](https://github.com/jeremienunez/vo-ip-agent-conversationnel)<br>*In development* | Place a SIP call and trace the audio through a Rust RTP relay. |
| [**PerceptionLab**](https://github.com/jeremienunez/vision-lab#prove-the-whole-flow) | Compare size, latency and `mAP50` across three ONNX exports. |

## Inside the portrait

I used a generated side view to estimate depth from a single portrait. As the face splits, the characters gather in the space between the two profiles and form words.

To keep the cheeks from flickering, the renderer holds each character in place through small changes in light.

You can find my name **six times** in the [plain text portrait](./portrait.txt#L26). The first match is on line 26.

```sh
name=JEREMIENUNEZ
grep -no "$name" portrait.txt
```

</details>

## 🛠️ Technical Arsenal

<table align="left">
  <tr>
    <td align="center" valign="middle" width="50%">
      <h4>🌐 Frontend</h4>
      <a href="https://github.com/jeremienunez/echotrack-frontend"><img src="https://skillicons.dev/icons?i=react" alt="React" title="React" width="30%"></a>
      <a href="https://github.com/jeremienunez/thalamus-usecase-ssa-/tree/main/apps/console"><img src="https://skillicons.dev/icons?i=ts" alt="TypeScript" title="TypeScript" width="30%"></a>
      <a href="https://github.com/jeremienunez/echotrack-frontend/tree/main/src"><img src="https://skillicons.dev/icons?i=js" alt="JavaScript" title="JavaScript" width="30%"></a><br>
      <a href="https://github.com/jeremienunez/golddy/tree/main/client"><img src="https://skillicons.dev/icons?i=vue" alt="Vue.js" title="Vue.js" width="30%"></a>
      <a href="https://github.com/jeremienunez/echotrack-frontend/blob/main/index.html"><img src="https://skillicons.dev/icons?i=html" alt="HTML5" title="HTML5" width="30%"></a>
      <a href="https://github.com/jeremienunez/echotrack-frontend/tree/main/src/styles"><img src="https://skillicons.dev/icons?i=css" alt="CSS" title="CSS" width="30%"></a><br>
      <a href="https://github.com/jeremienunez/echotrack-frontend/blob/main/tailwind.config.js"><img src="https://skillicons.dev/icons?i=tailwind" alt="Tailwind CSS" title="Tailwind CSS" width="30%"></a>
      <a href="https://github.com/jeremienunez/advanced-voice-agents-SDK/blob/main/starters/voip-rtc/vite.config.ts"><img src="https://skillicons.dev/icons?i=vite" alt="Vite" title="Vite" width="30%"></a>
      <a href="https://github.com/jeremienunez/thalamus-usecase-ssa-/tree/main/apps/console"><img src="https://skillicons.dev/icons?i=threejs" alt="Three.js" title="Three.js" width="30%"></a>
    </td>
    <td align="center" valign="middle" width="50%">
      <h4>⚙️ Backend &amp; DB</h4>
      <a href="https://github.com/jeremienunez/echo-track-backend"><img src="https://skillicons.dev/icons?i=nodejs" alt="Node.js" title="Node.js" width="30%"></a>
      <a href="https://github.com/jeremienunez/echo-track-backend/blob/main/src/app.module.ts"><img src="https://skillicons.dev/icons?i=nestjs" alt="NestJS" title="NestJS" width="30%"></a>
      <a href="https://github.com/jeremienunez/agent_loop"><img src="https://skillicons.dev/icons?i=fastapi" alt="FastAPI" title="FastAPI" width="30%"></a><br>
      <a href="https://github.com/jeremienunez/vision-lab#architecture"><img src="https://skillicons.dev/icons?i=postgres" alt="PostgreSQL" title="PostgreSQL" width="30%"></a>
      <a href="https://github.com/jeremienunez/thalamus-usecase-ssa-"><img src="https://skillicons.dev/icons?i=redis" alt="Redis" title="Redis" width="30%"></a>
      <a href="https://github.com/jeremienunez/advanced-voice-agents-SDK#quick-start"><img src="https://skillicons.dev/icons?i=bun" alt="Bun" title="Bun" width="30%"></a>
    </td>
  </tr>
</table>
<table align="left">
  <tr>
    <td align="center" valign="middle" width="50%">
      <h4>👁️ Systems &amp; AI</h4>
      <a href="https://github.com/jeremienunez/tacosGPU"><img src="https://skillicons.dev/icons?i=rust" alt="Rust" title="Rust" width="30%"></a>
      <a href="https://github.com/jeremienunez/tacosGPU/blob/main/reference/reference_run.cpp"><img src="https://skillicons.dev/icons?i=cpp" alt="C++" title="C++" width="30%"></a>
      <a href="https://github.com/jeremienunez/tacosGPU/blob/main/reference/CMakeLists.txt"><img src="https://skillicons.dev/icons?i=cmake" alt="CMake" title="CMake" width="30%"></a><br>
      <a href="https://github.com/jeremienunez/agent-classifier"><img src="https://skillicons.dev/icons?i=py" alt="Python" title="Python" width="30%"></a>
      <a href="https://github.com/jeremienunez/vision-lab/tree/main/worker"><img src="https://skillicons.dev/icons?i=pytorch" alt="PyTorch" title="PyTorch" width="30%"></a>
      <a href="https://github.com/jeremienunez/agent-classifier/blob/main/requirements.txt"><img src="https://skillicons.dev/icons?i=sklearn" alt="scikit-learn" title="scikit-learn" width="30%"></a>
    </td>
    <td align="center" valign="middle" width="50%">
      <h4>🔧 DevOps &amp; Tools</h4>
      <a href="https://github.com/jeremienunez/vo-ip-agent-conversationnel#with-docker"><img src="https://skillicons.dev/icons?i=docker" alt="Docker" title="Docker" width="30%"></a>
      <a href="https://github.com/jeremienunez/agent_loop/tree/main/infrastructure/terraform"><img src="https://skillicons.dev/icons?i=terraform" alt="Terraform" title="Terraform" width="30%"></a>
      <a href="https://github.com/jeremienunez/jeremienunez/commits/main/"><img src="https://skillicons.dev/icons?i=git" alt="Git" title="Git" width="30%"></a><br>
      <a href="https://github.com/jeremienunez/jeremienunez"><img src="https://skillicons.dev/icons?i=github" alt="GitHub" title="GitHub" width="30%"></a>
      <a href="https://github.com/jeremienunez/tacosGPU#status"><img src="https://skillicons.dev/icons?i=linux" alt="Linux" title="Linux" width="30%"></a>
      <a href="https://github.com/jeremienunez/vo-ip-agent-conversationnel/tree/main/config/grafana"><img src="https://skillicons.dev/icons?i=grafana" alt="Grafana" title="Grafana" width="30%"></a><br>
      <a href="https://github.com/jeremienunez/tacosGPU/actions"><img src="https://skillicons.dev/icons?i=githubactions" alt="GitHub Actions" title="GitHub Actions" width="30%"></a>
      <a href="https://github.com/jeremienunez/vo-ip-agent-conversationnel/tree/main/config/prometheus"><img src="https://skillicons.dev/icons?i=prometheus" alt="Prometheus" title="Prometheus" width="30%"></a>
      <a href="https://github.com/jeremienunez/vo-ip-agent-conversationnel/blob/main/scripts/smoke-test.sh"><img src="https://skillicons.dev/icons?i=bash" alt="Bash" title="Bash" width="30%"></a>
    </td>
  </tr>
</table>
<br clear="all">

## ⌨️ Terminal

Select a command to see its output.

<details>
<summary><picture><source media="(max-width: 640px)" srcset="./terminal/whoami-small.svg"><img src="./terminal/whoami.svg" width="93%" align="middle" alt="$ whoami"></picture></summary>

**Jérémie Nunez** · Rust, Python and TypeScript

I build voice agents, phone systems and tools for training computer vision models. I’m particularly interested in how software can help people think more clearly.

</details>

<details>
<summary><picture><source media="(max-width: 640px)" srcset="./terminal/projects-small.svg"><img src="./terminal/projects.svg" width="93%" align="middle" alt="$ explore projects"></picture></summary>

- [**Voice Agent SDK**](https://github.com/jeremienunez/advanced-voice-agents-SDK#voice-agent-studio) — Follow a voice agent’s tool calls as you talk to it.
- [**VoIP platform**](https://github.com/jeremienunez/vo-ip-agent-conversationnel#architecture) — Trace a call through a Rust telephone exchange.
- [**PerceptionLab**](https://github.com/jeremienunez/vision-lab#prove-the-whole-flow) — Go from a dataset to a trained detector and three ONNX exports.
- [**TacosGPU**](https://github.com/jeremienunez/tacosGPU#status) — Explore an experimental Rust inference engine for small language models.

</details>

<details>
<summary><picture><source media="(max-width: 640px)" srcset="./terminal/neuron-small.svg"><img src="./terminal/neuron.svg" width="93%" align="middle" alt="$ inspect neural-network"></picture></summary>

**One neuron, three inputs.** What will it output?

```text
inputs    [ 2, -1,  3 ]
weights   [ 1,  2, -1 ]
bias      +1
```

Multiply each input by its weight, add the results and the bias, then apply `ReLU(x) = max(0, x)`.

<details>
<summary><kbd>predict -2</kbd></summary>

You found the weighted sum including the bias. One step remains. What does ReLU do to a negative number?

</details>

<details>
<summary><kbd>predict 0</kbd></summary>

**Correct.** The sum is `2 − 2 − 3 + 1 = −2`. ReLU takes the larger of zero and −2, so the neuron outputs `0`.

</details>

</details>

<details>
<summary><picture><source media="(max-width: 640px)" srcset="./terminal/secret-small.svg"><img src="./terminal/secret.svg" width="93%" align="middle" alt="$ unlock secret"></picture></summary>

**Six signatures. Two hidden words.** Each line of my [ASCII portrait](./portrait.txt) that contains my name carries a pair of letters. Read each column from top to bottom.

```sh
name=JEREMIENUNEZ
grep "$name" portrait.txt |
  cut -c110-111
```

<details>
<summary><kbd>Show the letters</kbd></summary>

```text
LS
II
SL
TE
EN
NT
```

</details>

<details>
<summary><kbd>Reveal the answer</kbd></summary>

**LISTEN** and **SILENT** use the same six letters. Sometimes the best thing a voice agent can do is let you finish.

</details>

</details>

## 🌌 Project Galaxy

<!-- galaxy:start -->
<details>
<summary><picture><source media="(max-width: 640px)" srcset="./galaxy/cover-small.svg"><img src="./galaxy/cover.svg" width="93%" align="middle" alt="Open the star map with 13 projects and 14 forks"></picture></summary>

**Select a planet to open its repository.** My commits over the last 30 days determine its size and glow. Satellites show the tech stack.

<p><a href="https://github.com/jeremienunez/agent_loop"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-agent_loop.svg#still"><img src="./galaxy/planet-agent_loop.svg" width="32%" align="middle" alt="agent_loop · 11 commits in 30 days · Python, JavaScript, Shell" title="agent_loop · 11 commits in 30 days · Python, JavaScript, Shell"></picture></a><a href="https://github.com/jeremienunez/vision-lab"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-vision-lab.svg#still"><img src="./galaxy/planet-vision-lab.svg" width="36%" align="middle" alt="vision-lab · 6 commits in 30 days · Rust, JavaScript, Python" title="vision-lab · 6 commits in 30 days · Rust, JavaScript, Python"></picture></a><a href="https://github.com/jeremienunez/intention1.0"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-intention1.0.svg#still"><img src="./galaxy/planet-intention1.0.svg" width="32%" align="middle" alt="intention1.0 · 5 commits in 30 days · Jupyter Notebook, Python, Jinja" title="intention1.0 · 5 commits in 30 days · Jupyter Notebook, Python, Jinja"></picture></a><br>
<a href="https://github.com/jeremienunez/vo-ip-agent-conversationnel"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-vo-ip-agent-conversationnel.svg#still"><img src="./galaxy/planet-vo-ip-agent-conversationnel.svg" width="53%" align="middle" alt="vo-ip-agent-conversationnel · 47 commits in 30 days · Rust, Gherkin, Shell" title="vo-ip-agent-conversationnel · 47 commits in 30 days · Rust, Gherkin, Shell"></picture></a><a href="https://github.com/jeremienunez/thalamus-usecase-ssa-"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-thalamus-usecase-ssa-.svg#still"><img src="./galaxy/planet-thalamus-usecase-ssa-.svg" width="47%" align="middle" alt="thalamus-usecase-ssa- · 11 commits in 30 days · TypeScript, PLpgSQL, JavaScript" title="thalamus-usecase-ssa- · 11 commits in 30 days · TypeScript, PLpgSQL, JavaScript"></picture></a><br>
<a href="https://github.com/jeremienunez/golddy"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-golddy.svg#still"><img src="./galaxy/planet-golddy.svg" width="29%" align="middle" alt="golddy · 5 commits in 30 days · Python, TypeScript, Vue" title="golddy · 5 commits in 30 days · Python, TypeScript, Vue"></picture></a><a href="https://github.com/jeremienunez/tacosGPU"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-tacosGPU.svg#still"><img src="./galaxy/planet-tacosGPU.svg" width="42%" align="middle" alt="tacosGPU · 218 commits in 30 days · Python, Rust, Gherkin" title="tacosGPU · 218 commits in 30 days · Python, Rust, Gherkin"></picture></a><a href="https://github.com/jeremienunez/jeremienunez"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-jeremienunez.svg#still"><img src="./galaxy/planet-jeremienunez.svg" width="29%" align="middle" alt="jeremienunez · 7 commits in 30 days · Markdown, SVG, Python" title="jeremienunez · 7 commits in 30 days · Markdown, SVG, Python"></picture></a><br>
<a href="https://github.com/jeremienunez/echotrack-frontend"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-echotrack-frontend.svg#still"><img src="./galaxy/planet-echotrack-frontend.svg" width="45%" align="middle" alt="echotrack-frontend · 11 commits in 30 days · JavaScript, CSS, HTML" title="echotrack-frontend · 11 commits in 30 days · JavaScript, CSS, HTML"></picture></a><a href="https://github.com/jeremienunez/echo-track-backend"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-echo-track-backend.svg#still"><img src="./galaxy/planet-echo-track-backend.svg" width="55%" align="middle" alt="echo-track-backend · 8 commits in 30 days · TypeScript, JavaScript, Procfile" title="echo-track-backend · 8 commits in 30 days · TypeScript, JavaScript, Procfile"></picture></a><br>
<a href="https://github.com/jeremienunez/agent-classifier"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-agent-classifier.svg#still"><img src="./galaxy/planet-agent-classifier.svg" width="32%" align="middle" alt="agent-classifier · 6 commits in 30 days · Python" title="agent-classifier · 6 commits in 30 days · Python"></picture></a><a href="https://github.com/jeremienunez/advanced-voice-agents-SDK"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-advanced-voice-agents-SDK.svg#still"><img src="./galaxy/planet-advanced-voice-agents-SDK.svg" width="36%" align="middle" alt="advanced-voice-agents-SDK · 10 commits in 30 days · TypeScript, CSS, JavaScript" title="advanced-voice-agents-SDK · 10 commits in 30 days · TypeScript, CSS, JavaScript"></picture></a><a href="https://github.com/jeremienunez/zoo-arcadia-app2"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-zoo-arcadia-app2.svg#still"><img src="./galaxy/planet-zoo-arcadia-app2.svg" width="32%" align="middle" alt="zoo-arcadia-app2 · 2 commits in 30 days · HTML, CSS, JavaScript" title="zoo-arcadia-app2 · 2 commits in 30 days · HTML, CSS, JavaScript"></picture></a></p>

<details>
<summary>Flight log · commits and satellites</summary>

The [daily refresh](./.github/workflows/galaxy.yml) counts my commits on each default branch. Each orbit shows up to three languages, ranked by bytes of code. For this profile, the satellites represent the README, the artwork and the generator.

| Planet | Satellites |
| :--- | :--- |
| [Agent Loop](https://github.com/jeremienunez/agent_loop)<br>11 commits | <code>PY</code> Python · <code>JS</code> JavaScript · <code>SH</code> Shell |
| [Vision Lab](https://github.com/jeremienunez/vision-lab)<br>6 commits | <code>RS</code> Rust · <code>JS</code> JavaScript · <code>PY</code> Python |
| [Intention](https://github.com/jeremienunez/intention1.0)<br>5 commits | <code>NB</code> Jupyter Notebook · <code>PY</code> Python · <code>J2</code> Jinja |
| [VoIP](https://github.com/jeremienunez/vo-ip-agent-conversationnel)<br>47 commits | <code>RS</code> Rust · <code>GHK</code> Gherkin · <code>SH</code> Shell |
| [Thalamus](https://github.com/jeremienunez/thalamus-usecase-ssa-)<br>11 commits | <code>TS</code> TypeScript · <code>PG</code> PLpgSQL · <code>JS</code> JavaScript |
| [golddy](https://github.com/jeremienunez/golddy)<br>5 commits | <code>PY</code> Python · <code>TS</code> TypeScript · <code>VUE</code> Vue |
| [tacosGPU](https://github.com/jeremienunez/tacosGPU)<br>218 commits | <code>PY</code> Python · <code>RS</code> Rust · <code>GHK</code> Gherkin |
| [Profile](https://github.com/jeremienunez/jeremienunez)<br>7 commits | <code>MD</code> Markdown · <code>SVG</code> SVG · <code>PY</code> Python |
| [Echo / UI](https://github.com/jeremienunez/echotrack-frontend)<br>11 commits | <code>JS</code> JavaScript · <code>CSS</code> CSS · <code>HT</code> HTML |
| [Echo / API](https://github.com/jeremienunez/echo-track-backend)<br>8 commits | <code>TS</code> TypeScript · <code>JS</code> JavaScript · <code>PR</code> Procfile |
| [Classifier](https://github.com/jeremienunez/agent-classifier)<br>6 commits | <code>PY</code> Python |
| [Voice SDK](https://github.com/jeremienunez/advanced-voice-agents-SDK)<br>10 commits | <code>TS</code> TypeScript · <code>CSS</code> CSS · <code>JS</code> JavaScript |
| [Arcadia](https://github.com/jeremienunez/zoo-arcadia-app2)<br>2 commits | <code>HT</code> HTML · <code>CSS</code> CSS · <code>JS</code> JavaScript |

</details>

<details>
<summary>Outer orbit · 14 forks</summary>

<p><a href="https://github.com/jeremienunez/AI-Scientist-v2"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-AI-Scientist-v2.svg#still"><img src="./galaxy/planet-AI-Scientist-v2.svg" width="32%" align="middle" alt="AI-Scientist-v2 · 0 commits in 30 days · Python, TeX, BibTeX Style" title="AI-Scientist-v2 · 0 commits in 30 days · Python, TeX, BibTeX Style"></picture></a><a href="https://github.com/jeremienunez/airllm"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-airllm.svg#still"><img src="./galaxy/planet-airllm.svg" width="36%" align="middle" alt="airllm · 0 commits in 30 days · Jupyter Notebook, Python, Shell" title="airllm · 0 commits in 30 days · Jupyter Notebook, Python, Shell"></picture></a><a href="https://github.com/jeremienunez/BrowserGym"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-BrowserGym.svg#still"><img src="./galaxy/planet-BrowserGym.svg" width="32%" align="middle" alt="BrowserGym · 0 commits in 30 days · Python, HTML, JavaScript" title="BrowserGym · 0 commits in 30 days · Python, HTML, JavaScript"></picture></a><br>
<a href="https://github.com/jeremienunez/claude-flow"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-claude-flow.svg#still"><img src="./galaxy/planet-claude-flow.svg" width="53%" align="middle" alt="claude-flow · 0 commits in 30 days · TypeScript, JavaScript, Python" title="claude-flow · 0 commits in 30 days · TypeScript, JavaScript, Python"></picture></a><a href="https://github.com/jeremienunez/hermes-agent"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-hermes-agent.svg#still"><img src="./galaxy/planet-hermes-agent.svg" width="47%" align="middle" alt="hermes-agent · 0 commits in 30 days · Python, TypeScript, JavaScript" title="hermes-agent · 0 commits in 30 days · Python, TypeScript, JavaScript"></picture></a><br>
<a href="https://github.com/jeremienunez/mempalace"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-mempalace.svg#still"><img src="./galaxy/planet-mempalace.svg" width="29%" align="middle" alt="mempalace · 0 commits in 30 days · Python, Shell" title="mempalace · 0 commits in 30 days · Python, Shell"></picture></a><a href="https://github.com/jeremienunez/Mindwtr"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-Mindwtr.svg#still"><img src="./galaxy/planet-Mindwtr.svg" width="42%" align="middle" alt="Mindwtr · 0 commits in 30 days · TypeScript, Rust, JavaScript" title="Mindwtr · 0 commits in 30 days · TypeScript, Rust, JavaScript"></picture></a><a href="https://github.com/jeremienunez/obscura"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-obscura.svg#still"><img src="./galaxy/planet-obscura.svg" width="29%" align="middle" alt="obscura · 0 commits in 30 days · Rust" title="obscura · 0 commits in 30 days · Rust"></picture></a><br>
<a href="https://github.com/jeremienunez/pulse"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-pulse.svg#still"><img src="./galaxy/planet-pulse.svg" width="34%" align="middle" alt="pulse · 0 commits in 30 days · Rust, HTML, JavaScript" title="pulse · 0 commits in 30 days · Rust, HTML, JavaScript"></picture></a><a href="https://github.com/jeremienunez/ScreenAgent"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-ScreenAgent.svg#still"><img src="./galaxy/planet-ScreenAgent.svg" width="32%" align="middle" alt="ScreenAgent · 0 commits in 30 days · Python, Shell, Jinja" title="ScreenAgent · 0 commits in 30 days · Python, Shell, Jinja"></picture></a><a href="https://github.com/jeremienunez/self-operating-computer"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-self-operating-computer.svg#still"><img src="./galaxy/planet-self-operating-computer.svg" width="34%" align="middle" alt="self-operating-computer · 0 commits in 30 days · Python" title="self-operating-computer · 0 commits in 30 days · Python"></picture></a><br>
<a href="https://github.com/jeremienunez/twenty"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-twenty.svg#still"><img src="./galaxy/planet-twenty.svg" width="32%" align="middle" alt="twenty · 0 commits in 30 days · TypeScript, MDX, JavaScript" title="twenty · 0 commits in 30 days · TypeScript, MDX, JavaScript"></picture></a><a href="https://github.com/jeremienunez/UI-TARS-matformer"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-UI-TARS-matformer.svg#still"><img src="./galaxy/planet-UI-TARS-matformer.svg" width="36%" align="middle" alt="UI-TARS-matformer · 0 commits in 30 days · TypeScript, MDX, CSS" title="UI-TARS-matformer · 0 commits in 30 days · TypeScript, MDX, CSS"></picture></a><a href="https://github.com/jeremienunez/webarena"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/planet-webarena.svg#still"><img src="./galaxy/planet-webarena.svg" width="32%" align="middle" alt="webarena · 0 commits in 30 days · Python, HTML, Jupyter Notebook" title="webarena · 0 commits in 30 days · Python, HTML, Jupyter Notebook"></picture></a></p>

| Planet | Satellites |
| :--- | :--- |
| [AI Scientist](https://github.com/jeremienunez/AI-Scientist-v2)<br>0 commits | <code>PY</code> Python · <code>TEX</code> TeX · <code>BIB</code> BibTeX Style |
| [airllm](https://github.com/jeremienunez/airllm)<br>0 commits | <code>NB</code> Jupyter Notebook · <code>PY</code> Python · <code>SH</code> Shell |
| [BrowserGym](https://github.com/jeremienunez/BrowserGym)<br>0 commits | <code>PY</code> Python · <code>HT</code> HTML · <code>JS</code> JavaScript |
| [claude-flow](https://github.com/jeremienunez/claude-flow)<br>0 commits | <code>TS</code> TypeScript · <code>JS</code> JavaScript · <code>PY</code> Python |
| [hermes-agent](https://github.com/jeremienunez/hermes-agent)<br>0 commits | <code>PY</code> Python · <code>TS</code> TypeScript · <code>JS</code> JavaScript |
| [mempalace](https://github.com/jeremienunez/mempalace)<br>0 commits | <code>PY</code> Python · <code>SH</code> Shell |
| [Mindwtr](https://github.com/jeremienunez/Mindwtr)<br>0 commits | <code>TS</code> TypeScript · <code>RS</code> Rust · <code>JS</code> JavaScript |
| [obscura](https://github.com/jeremienunez/obscura)<br>0 commits | <code>RS</code> Rust |
| [pulse](https://github.com/jeremienunez/pulse)<br>0 commits | <code>RS</code> Rust · <code>HT</code> HTML · <code>JS</code> JavaScript |
| [ScreenAgent](https://github.com/jeremienunez/ScreenAgent)<br>0 commits | <code>PY</code> Python · <code>SH</code> Shell · <code>J2</code> Jinja |
| [Self Operating](https://github.com/jeremienunez/self-operating-computer)<br>0 commits | <code>PY</code> Python |
| [twenty](https://github.com/jeremienunez/twenty)<br>0 commits | <code>TS</code> TypeScript · <code>MDX</code> MDX · <code>JS</code> JavaScript |
| [UI-TARS](https://github.com/jeremienunez/UI-TARS-matformer)<br>0 commits | <code>TS</code> TypeScript · <code>MDX</code> MDX · <code>CSS</code> CSS |
| [webarena](https://github.com/jeremienunez/webarena)<br>0 commits | <code>PY</code> Python · <code>HT</code> HTML · <code>NB</code> Jupyter Notebook |

</details>

</details>
<!-- galaxy:end -->
