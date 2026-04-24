# AI Patent Classification Data

This repository provides the AI patent classification dataset for:

> Chen, M.A. and Wang, J. (2026). *Displacement Versus Augmentation: The Effects of AI on Employment Dynamics and Firm Value*. Working paper. Available at SSRN: https://ssrn.com/abstract=5246388

---

## Dataset Description

We apply large language models (LLMs) to the full text of U.S. patent applications and grants from the USPTO Bulk Data Storage System (BDSS) to identify and classify AI-related patents between **2007 and 2023**. Each AI patent is assigned to one or more of **seven functional categories** based on the type of cognitive task it performs.

This is a **patent-level dataset**. Each observation is a unique patent, identified by its USPTO grant number, application year, grant year, and AI functional type classification.

---

## Conceptual Background: AI and Human Intelligence

A commonly-held view is that AI consists of computing systems that can perform tasks traditionally requiring human intelligence (Simon, 1977; Korteling et al., 2021). This framing motivates our approach to classifying AI by functional capabilities that parallel major aspects of human cognition.

We draw upon the unified theory of cognition proposed by Allen Newell (1990), a founder of modern AI, which holds that all human cognitive behavior arises from mechanisms in six major areas: (1) problem-solving, decision-making, routine action; (2) memory, learning, skill; (3) perception, motor behavior; (4) language; (5) motivation, emotion; and (6) imagining, dreaming, daydreaming.

Extending Newell's theory into a parsimonious framework for classifying AI, we synthesize descriptions from the psychology, cognitive science, and computer science literatures to propose **seven functional AI capabilities**. Three of Newell's cognitive areas map directly to single AI capabilities — Language, Decision-Making, and Learning. Perception and Motor Control are treated as two distinct but related capabilities. Engagement (with human users or the environment) represents Newell's motivation/emotion mechanisms, and Creativity (generation of novel content) embodies his imagining/daydreaming processes.

---

## AI Patent Typology

Patents are classified into seven functional types, ordered according to Newell's theory:

| # | Type | Description |
|---|---|---|
| 1 | Language | Understanding and using language through speaking, listening, reading, or writing |
| 2 | Perception | Gathering, organizing, and identifying sensory information from external stimuli to gain awareness of the environment |
| 3 | Motor Control | Guiding or controlling the movement of physical objects in response to the environment |
| 4 | Engagement | Understanding, interacting with, and responding to the behavior of users |
| 5 | Decision-Making | Evaluating options based on relevant information and subsequently choosing an alternative or course of action |
| 6 | Learning | Acquiring new knowledge or conclusions based on evidence, logical reasoning, heuristic reasoning, skills, or values |
| 7 | Creativity | Transcending traditional ideas, rules, patterns, or relationships to generate new ideas, forms, methods, interpretations, or possibilities |

---

## Classification Methodology

### LLM-Based Classification

We use the open-source generative AI model **Qwen2.5-14b-Instruct**, developed by Alibaba Cloud and released in September 2024 under an open-source license for broad commercial and research use. The model features 14.8 billion parameters and was trained on approximately 18 trillion tokens (https://github.com/QwenLM/Qwen2.5). As of October 2024, it was the top-performing LLM in its size class, outperforming larger proprietary models such as Gemini-1.5-Pro, Claude 3-Opus, and GPT-4 Turbo on engineering benchmarks.

Classification proceeds in two steps:

1. **AI identification**: For each of the 5,323,321 patent applications in the sample (2007–2023), the LLM is prompted with a yes/no question combined with the patent abstract — e.g.:
   > *"Is the following invention directly related to artificial intelligence? Respond with just YES or NO. Abstract: [patent abstract text]"*

2. **AI type classification**: For each AI-identified patent, seven separate yes/no queries determine whether it belongs to each functional type — e.g., for Perception:
   > *"Is the following invention directly related to artificial intelligence that has perceptual ability? Respond with just YES or NO. [patent abstract text]"*

   A patent may be assigned to more than one type.

### Validation

We validate the LLM classifications using an **LLM-as-a-judge** approach (Zheng, 2023; Gu, 2025; Li, 2025). A stratified random sample of Qwen2.5-14b-Instruct inferences (500 patent applications per year, 2007–2023) are re-evaluated by four state-of-the-art frontier models. For AI type classifications, the sample is drawn from among patents previously identified as AI-related, yielding 59,500 type-level inferences (8,500 patents x 7 types). Each inference is re-prompted with an explanation request, and each judge model is asked to determine whether the response is CORRECT or INCORRECT.

**Judge models** (all ranked at or near the top of the LMArena leaderboard among 234 models as of August 2025):

| Judge Model | Developer | Release Date |
|---|---|---|
| Gemini 2.5 Pro | Google DeepMind | June 17, 2025 |
| Claude Opus 4.1 | Anthropic | August 5, 2025 |
| GPT 4.1 | OpenAI | April 14, 2025 |
| DeepSeek R1 0528 | DeepSeek | May 28, 2025 |

**Validation accuracy by AI type** (% of inferences judged correct):

| AI Type | Gemini 2.5 Pro | Claude Opus 4.1 | GPT 4.1 | DeepSeek R1 0528 |
|---|---|---|---|---|
| Any AI (vs. non-AI) | 97.7% | 96.0% | 97.0% | 98.2% |
| Language | 95.6% | 92.5% | 97.1% | 97.0% |
| Perception | 92.2% | 82.6% | 93.6% | 95.7% |
| Motor Control | 96.6% | 95.9% | 97.9% | 97.9% |
| Engagement | 90.5% | 77.2% | 87.7% | 91.6% |
| Decision-Making | 89.5% | 83.0% | 91.8% | 89.6% |
| Learning | 89.2% | 77.3% | 84.0% | 87.8% |
| Creativity | 96.7% | 94.0% | 97.1% | 98.8% |

In addition to quantitative validation, we manually review numerous patent classifications and explanations from Qwen2.5-14b-Instruct. These reviews confirm that the model can differentiate fine shades of meaning in patent abstracts — for example, correctly identifying perception-based AI in a patent that does not use the term "perception" explicitly, and correctly excluding a patent involving automated alerts from the engagement category because it does not involve AI-driven conversational interaction with users. Illustrative examples for each AI type are provided in the Internet Appendix.

---

## Key Variables

| Variable | Description |
|---|---|
| `patent_id` | USPTO patent grant number |
| `app_year` | Patent application year |
| `grant_year` | Patent grant year |
| `ai_type` | AI functional category (1–7; see typology above) |
| `ai_type_label` | AI functional category label (e.g., `Language`, `Perception`) |

---

## Data Notes

- Analysis uses patent **application year** rather than grant year as the primary event date.
- AI classification is performed at the patent level using LLMs applied to full patent text (title, abstract, and claims).
- The dataset covers utility patents from the USPTO Bulk Data Storage System (BDSS).
- A single patent may be assigned to more than one functional type.

---

## License

This dataset is made available under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) license. You are free to share and adapt the data for any purpose, provided appropriate credit is given.

---

## How to Cite

If you use this dataset, please cite:

```bibtex
@unpublished{ChenWang2026,
  author  = {Chen, Mark A. and Wang, Joanna},
  title   = {Displacement Versus Augmentation: The Effects of {AI} on Employment Dynamics and Firm Value},
  note    = {Working paper. Available at SSRN: https://ssrn.com/abstract=5246388},
  year    = {2026},
}
```

---

## Contact

For questions about the data, please contact:

- Mark A. Chen — Georgia State University (machen@gsu.edu)
- Joanna Wang — Peking University HSBC Business School (joannawang@phbs.pku.edu.cn)
