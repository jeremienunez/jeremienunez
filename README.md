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
