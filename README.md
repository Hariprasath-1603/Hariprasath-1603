<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img width="100%" src="assets/hero-dark.svg" alt="Hari Prasath SM — Living AI Lab. AI and ML engineer working on agents, generative AI and ML systems.">
</picture>

<p align="center">
  <strong>AI and Data Science at SIET</strong> · Open to full-time ML and agentic AI roles
</p>

<p align="center">
  <a href="https://hariprasath-sm.tech/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/sm-hari-prasath/">LinkedIn</a> ·
  <a href="mailto:sm.hariprasath16@gmail.com">Email</a> ·
  <a href="https://leetcode.com/u/hariprasath-sm/">600+ LeetCode problems solved</a>
</p>

## Explore the lab

**[Research agents](https://github.com/Hariprasath-1603#user-content-agentscholar) · [Image generation](https://github.com/Hariprasath-1603#user-content-visioncrafter) · [Healthcare API](https://github.com/Hariprasath-1603#user-content-healops) · [Computer vision](https://github.com/Hariprasath-1603#user-content-blinksense)**

[Patent application](https://github.com/Hariprasath-1603#user-content-patent-application) · [Tools](https://github.com/Hariprasath-1603#user-content-tools-by-project) · [Lab notebook](https://github.com/Hariprasath-1603#user-content-lab-notebook) · [Activity](https://github.com/Hariprasath-1603#user-content-activity)

Select a diagram to open the code, or expand a question to see how the system works.

## AgentScholar

Four LangGraph agents turn a research question into a report with citations.

[![AgentScholar research workflow from planning through source scoring and synthesis to a cited report](projects/agentscholar.svg)](https://github.com/Hariprasath-1603/AgentScholar)

<details>
<summary><strong>How do the agents handle conflicting sources?</strong></summary>

The planner breaks a topic into smaller questions. The searcher scores each source, the synthesizer weighs conflicting evidence, and the writer links claims to sources.

The searcher filters sources below a configurable score of 40 out of 100. The synthesizer gives priority to sources scoring 70 or higher. Those scores help decide what to read first. Readers can follow the citations to check the claims themselves.

**Tools** · Python · LangGraph · LangChain · Ollama · Qwen2.5-7B · SQLite

</details>

[View code](https://github.com/Hariprasath-1603/AgentScholar) · [Back to the lab](https://github.com/Hariprasath-1603#user-content-explore-the-lab)

## VisionCrafter

A PyTorch generator turns 100 random numbers into a 64 × 64 RGB image.

[![GAN training path from noise through a DCGAN-style generator to an RGB image evaluated by GoogLeNet](projects/visioncrafter.svg)](https://github.com/Hariprasath-1603/VisionCrafter)

<details>
<summary><strong>How does the generator learn?</strong></summary>

During training, a GoogLeNet discriminator learns to distinguish generated images from real ones. The generator uses that feedback to improve its samples. I track training in TensorBoard and inspect the results in Gradio.

**Tools** · PyTorch · TensorBoard · Gradio

</details>

[View code](https://github.com/Hariprasath-1603/VisionCrafter) · [Back to the lab](https://github.com/Hariprasath-1603#user-content-explore-the-lab)

### Patent application

> **Text-to-image generation**  
> Published patent application **202541052471** · June 2025  
> My text-to-image research combines BERT text embeddings with a GAN to guide image generation with a written prompt. The public VisionCrafter repository documents the noise-driven GAN.

## HealOPS

A healthcare API handles records and queues notifications in the background.

[![FastAPI connected to PostgreSQL for records, Redis for caching and RabbitMQ for notifications](projects/healops.svg)](https://github.com/Hariprasath-1603/HealOPS)

<details>
<summary><strong>Why use three different services?</strong></summary>

PostgreSQL stores records, Redis caches responses, and RabbitMQ queues notifications. This lets the API finish a request before the notification is delivered.

**Tools** · FastAPI · PostgreSQL · Redis · RabbitMQ · Docker Compose

</details>

[View code](https://github.com/Hariprasath-1603/HealOPS) · [Back to the lab](https://github.com/Hariprasath-1603#user-content-explore-the-lab)

## BlinkSense

BlinkSense tracks eye closure across webcam frames and triggers a visual and audible alert.

[![Six eye landmarks and an illustrative eye aspect ratio trace showing a blink followed by a longer dip below the threshold](projects/blinksense.svg)](https://github.com/Hariprasath-1603/BlinkSense)

<details>
<summary><strong>How can a camera tell a blink from sustained closure?</strong></summary>

A single frame can look the same in both cases. BlinkSense measures the eye aspect ratio across frames and checks how long it stays below a threshold. [Try the frame-rate puzzle](https://github.com/Hariprasath-1603#user-content-lab-notebook).

**Tools** · OpenCV · dlib · NumPy · SciPy

</details>

[View code](https://github.com/Hariprasath-1603/BlinkSense) · [Back to the lab](https://github.com/Hariprasath-1603#user-content-explore-the-lab)

## Tools by project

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

**Try the BlinkSense puzzle** · A driver closes their eyes for one second. The detector sounds an alarm after 30 consecutive closed frames. Which camera triggers it?

<details>
<summary>The 15 fps camera</summary>

It records only 15 closed frames. At that rate the detector needs two seconds to trigger.

</details>

<details>
<summary>The 60 fps camera</summary>

Correct. It reaches 30 closed frames in half a second. Measuring elapsed time with a monotonic clock would make the delay independent of frame rate.

</details>

<details>
<summary>Both cameras</summary>

Both observe one second of closure, but only one captures at least 30 frames. The detector counts frames, so the sampling rate matters.

</details>

<details>
<summary>AgentScholar field note · What should survive a failed search?</summary>

In AgentScholar, a circuit breaker limits calls to a failing service. SQLite checkpoints preserve workflow progress. A separate seven-day cache lets repeat queries reuse earlier research.

[See the recovery design](https://github.com/Hariprasath-1603/AgentScholar#circuit-breaker-states)

</details>

<details>
<summary>Experiments I'd run next</summary>

- **Source ranking** · When two sources disagree, how often does the higher-scoring source match a human review?
- **Generation** · With the same noise vector at every checkpoint, which visual features emerge first?
- **Blink detection** · How does changing the webcam frame rate affect the delay before an alert?

</details>

## Activity

[![GitHub contributions over the latest 52 weeks, including active days, last seven days and peak daily count](assets/neural-contributions.svg)](https://github.com/Hariprasath-1603?tab=overview)

Each column covers seven days. Larger nodes mean more contributions. Amber marks the busiest days, and lines connect activity across adjacent weeks.

<details>
<summary>GitHub and LeetCode stats</summary>

[Public repositories](https://github.com/Hariprasath-1603?tab=repositories) · [Contribution history](https://github.com/Hariprasath-1603) · [LeetCode submissions and solve counts](https://leetcode.com/u/hariprasath-sm/)

The [daily workflow](.github/workflows/update-profile.yml) rebuilds this map from GitHub's contribution calendar. [Read the generator](scripts/activity.py).

</details>

![End of lab notes](assets/footer.svg)

<p align="center">
  <a href="https://github.com/Hariprasath-1603#user-content-explore-the-lab">Back to the lab</a> ·
  <a href="mailto:sm.hariprasath16@gmail.com">Suggest an experiment</a>
</p>
