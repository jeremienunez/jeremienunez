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
