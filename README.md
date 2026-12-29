<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img width="100%" src="assets/hero-dark.svg" alt="Hari Prasath SM — Living AI Lab. AI and ML engineer working on agents, generative AI and ML systems.">
</picture>

I build software that turns research questions into cited reports, learns to generate images, and detects sustained eye closure in video. My background is in **AI and Data Science at SIET**.

I'm open to full-time roles in machine learning and agentic AI.

[Portfolio](https://hariprasath-sm.tech/) · [LinkedIn](https://www.linkedin.com/in/hari-prasath-sm/) · [Email me](mailto:sm.hariprasath16@gmail.com) · [600+ problems solved on LeetCode](https://leetcode.com/u/hariprasath-sm/)

[Research agents](#agentscholar) · [Image generation](#visioncrafter) · [Patent application](#patent-application) · [Engineering](#engineering) · [Notebook](#lab-notebook) · [Activity](#activity)

## AgentScholar

**How do you turn one question into a report a reader can check?**

I split the work across four LangGraph agents. The planner breaks a topic into smaller questions. The searcher scores each source, the synthesizer weighs conflicting evidence, and the writer produces a report with citations.

[![AgentScholar research workflow from planning through source scoring and synthesis to a cited report](projects/agentscholar.svg)](https://github.com/Hariprasath-1603/AgentScholar)

The searcher filters sources below a configurable score of 40 out of 100. The synthesizer gives priority to sources scoring 70 or higher. Those scores help decide what to read first. Readers can follow the citations to check the claims themselves.

[Explore AgentScholar](https://github.com/Hariprasath-1603/AgentScholar) · Python · LangGraph · LangChain · Ollama · Qwen2.5-7B · SQLite

## VisionCrafter

**What can a generator learn from 100 random numbers?**

The generator turns a noise vector into a 64 × 64 RGB image. During training, a GoogLeNet discriminator learns to distinguish generated images from real ones. I use TensorBoard to track training and Gradio to sample the generator.

[![GAN training path from noise through a DCGAN-style generator to an RGB image evaluated by GoogLeNet](projects/visioncrafter.svg)](https://github.com/Hariprasath-1603/VisionCrafter)

[Explore VisionCrafter](https://github.com/Hariprasath-1603/VisionCrafter) · PyTorch · TensorBoard · Gradio

### Patent application

> **Text-to-image generation**  
> Published patent application **202541052471** · June 2025  
> My text-to-image research combines BERT text embeddings with a GAN to guide image generation with a written prompt. The public VisionCrafter repository documents the noise-driven GAN.

## Engineering

### [HealOPS](https://github.com/Hariprasath-1603/HealOPS)

I built a healthcare API with FastAPI and Docker Compose. PostgreSQL stores records, Redis caches responses, and RabbitMQ queues notifications so a request can finish before the notification is delivered.

[![FastAPI connected to PostgreSQL for records, Redis for caching and RabbitMQ for notifications](projects/healops.svg)](https://github.com/Hariprasath-1603/HealOPS)

### [BlinkSense](https://github.com/Hariprasath-1603/BlinkSense)

A blink and a prolonged closure can look identical in a single frame. BlinkSense tracks eye landmarks across webcam frames with OpenCV and dlib. Sustained closure triggers an audible and visual alert.

[![Six eye landmarks and an illustrative eye aspect ratio trace showing a blink followed by a longer dip below the threshold](projects/blinksense.svg)](https://github.com/Hariprasath-1603/BlinkSense)

### Tools by project

![Python project map connecting AgentScholar, VisionCrafter, HealOPS and BlinkSense to their main tools](assets/knowledge-graph.svg)

<details>
<summary>More tools and team projects</summary>

- **Retrieval and inference** · FAISS, ChromaDB, Hugging Face, Groq
- **Models and numerical computing** · TensorFlow, NumPy, SciPy
- **Apps and infrastructure** · Dart, Flutter, Supabase, Firebase, Streamlit, AWS
- **SIH 2025** · Our five-person team built an agricultural assistant with React, FastAPI and Groq.
- **VIT Hackathon** · Our five-person team built a medical retrieval-augmented generation system in 24 hours.

</details>

## Lab notebook

### What should survive a failed search?

In AgentScholar, a circuit breaker limits calls to a failing service. SQLite checkpoints preserve workflow progress. A separate seven-day cache lets repeat queries reuse earlier research.

[See the recovery design](https://github.com/Hariprasath-1603/AgentScholar#circuit-breaker-states)

### Experiments I'd run next

- **Source ranking** · When two sources disagree, how often does the higher-scoring source match a human review?
- **Generation** · With the same noise vector at every checkpoint, which visual features emerge first?
- **Blink detection** · How does changing the webcam frame rate affect the delay before an alert?

## Activity

[![GitHub contributions over the latest 52 weeks, including active days, last seven days and peak daily count](assets/neural-contributions.svg)](https://github.com/Hariprasath-1603?tab=overview)

Each column covers seven days. Larger nodes mean more contributions. Amber marks the busiest days, and lines connect activity across adjacent weeks.

<details>
<summary>GitHub and LeetCode stats</summary>

[Public repositories](https://github.com/Hariprasath-1603?tab=repositories) · [Contribution history](https://github.com/Hariprasath-1603) · [LeetCode submissions and solve counts](https://leetcode.com/u/hariprasath-sm/)

The [daily workflow](.github/workflows/update-profile.yml) rebuilds this map from GitHub's contribution calendar. [Read the generator](scripts/activity.py).

</details>

<details>
<summary>Open the hidden layer</summary>

**A debugging puzzle** · A driver closes their eyes for one second. One camera captures 15 closed frames, another captures 60. A detector alerts after 30 consecutive closed frames. Which camera sounds the alarm?

<details>
<summary>Reveal the answer</summary>

Only the 60 fps camera. The same threshold gives a two-second delay at 15 fps and a half-second delay at 60 fps. Try measuring elapsed time with a monotonic clock instead.

</details>
</details>

![End of lab notes](assets/footer.svg)

**Working on research agents or generative models?** [Send me a question or an experiment](mailto:sm.hariprasath16@gmail.com).
