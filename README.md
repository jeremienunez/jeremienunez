<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./portrait.png">
  <img src="./portrait.gif" width="100%" alt="Jérémie Nunez. An ASCII face splits into two profiles. The characters between them spell out my name and the areas I work on." />
</picture>

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./still-life/coffee-small-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./still-life/coffee-still.svg">
  <source media="(max-width: 640px)" srcset="./still-life/coffee-small.svg">
  <img src="./still-life/coffee.svg" width="100%" alt="Jérémie Nunez. I build voice agents, phone systems and tools for training computer vision models. How I Think About Technology. I am fascinated by the moment where an idea becomes a system — where abstract thinking turns into something useful, scalable, and alive.">
</picture>

## What I Am Interested In

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./still-life/knight-small-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./still-life/knight-still.svg">
  <source media="(max-width: 640px)" srcset="./still-life/knight-small.svg">
  <img src="./still-life/knight.svg" width="100%" alt="Artificial Intelligence. I am deeply interested in how intelligent systems can help people think better, build faster, and interact with technology in more natural ways. I like exploring how AI systems can reason, assist, automate, explain, and collaborate with humans. Human Reasoning. How do people make decisions? How can software reduce cognitive load? How can AI help humans think more clearly?">
</picture>

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./still-life/arch-small-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./still-life/arch-still.svg">
  <source media="(max-width: 640px)" srcset="./still-life/arch-small.svg">
  <img src="./still-life/arch.svg" width="100%" alt="Software Architecture. Good architecture feels almost invisible. When it is done well, the product feels simple, even if the system behind it is complex. Machine Learning. I am interested in machine learning as a bridge between data, behavior, and intelligence.">
</picture>

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./still-life/voice-small-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./still-life/voice-still.svg">
  <source media="(max-width: 640px)" srcset="./still-life/voice-small.svg">
  <img src="./still-life/voice.svg" width="100%" alt="Voice &amp; Natural Interfaces. I am interested in voice interfaces, conversational agents, and systems that feel closer to human interaction. Systems That Create Leverage. I am drawn to tools that multiply what a person can do. They save time, clarify decisions, and turn knowledge into action.">
</picture>

<details>
<summary>Read the animated text</summary>

### Jérémie Nunez

I build voice agents, phone systems and tools for training computer vision models.

### How I Think About Technology

I am fascinated by the moment where an idea becomes a system — where abstract thinking turns into something useful, scalable, and alive.

### Artificial Intelligence

I am deeply interested in how intelligent systems can help people think better, build faster, and interact with technology in more natural ways. I like exploring how AI systems can reason, assist, automate, explain, and collaborate with humans.

### Human Reasoning

How do people make decisions? How can software reduce cognitive load? How can AI help humans think more clearly?

### Software Architecture

Good architecture feels almost invisible. When it is done well, the product feels simple, even if the system behind it is complex.

### Machine Learning

I am interested in machine learning as a bridge between data, behavior, and intelligence.

### Voice & Natural Interfaces

I am interested in voice interfaces, conversational agents, and systems that feel closer to human interaction.

### Systems That Create Leverage

I am drawn to tools that multiply what a person can do. They save time, clarify decisions, and turn knowledge into action.

</details>

## Selected projects

- **[Voice Agent SDK](https://github.com/jeremienunez/advanced-voice-agents-SDK#voice-agent-studio)** · Follow a live transcript alongside the agent’s tool calls. Inspect the arguments of a pending action before you approve it. *Alpha.*
- **[VoIP platform](https://github.com/jeremienunez/vo-ip-agent-conversationnel)** · A telephone exchange in Rust. It registers phones over SIP, routes calls and relays audio over RTP. *In development.*
- **[PerceptionLab](https://github.com/jeremienunez/vision-lab#prove-the-whole-flow)** · Freeze a dataset version, train a detector and compare the size, latency and accuracy of three ONNX exports.

<details>
<summary>Inside the portrait</summary>

Some of the lighter parts of my face are drawn with the letters of my name. Open the [plain text portrait](./portrait.txt) in a monospaced font or search it from a terminal.

```sh
grep -n 'JEREMIENUNEZ' portrait.txt
```

I started with a portrait and generated a side view to estimate the shape of my face. As the two halves turn, the characters between them regroup to spell out the words. When a cheek moves only slightly, the renderer holds on to the same characters to keep them from flickering.

</details>
