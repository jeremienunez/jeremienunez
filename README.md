<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./portrait.png">
  <img src="./portrait.gif" width="100%" alt="Jérémie Nunez. An ASCII face splits into two profiles. The characters between them spell out my name and the areas I work on." />
</picture>

I’m Jérémie Nunez. I build voice agents, phone systems and tools for training computer vision models.

“Call me at five” sounds like a complete instruction. Then comes *wait*.

If the caller changes their mind mid-sentence, what has the software already done? That’s the question behind this [14-second ASCII conversation](./dialogue.mp4). Both voices are synthetic.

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
