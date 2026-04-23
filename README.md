# AI Patent Classification Data

This repository provides the AI patent classification dataset for:

> Chen, M.A. and Wang, J. (2026). *Displacement Versus Augmentation: The Effects of AI on Employment Dynamics and Firm Value*. Working paper. Available at SSRN: https://ssrn.com/abstract=5246388

---

## Dataset Description

We apply large language models (LLMs) to the full text of U.S. patent applications and grants from the USPTO Bulk Data Storage System (BDSS) to identify and classify AI-related patents between **2007 and 2023**. Each AI patent is assigned to one of **seven functional categories** based on the type of cognitive task it performs.

This is a **patent-level dataset**. Each observation is a unique patent, identified by its USPTO grant number, application year, grant year, and AI functional type classification.

---

## AI Patent Typology

Patents are classified into seven functional types:

| Type | Description |
|---|---|
| Language | Natural language processing, speech recognition, text generation |
| Decision-Making | Reasoning, planning, optimization, autonomous decision systems |
| Engagement | Human–computer interaction, personalization, recommendation |
| Learning | Machine learning, model training, adaptive systems |
| Creativity | Generative AI, design, synthesis of novel content |
| Perception | Computer vision, image/audio recognition, sensing |
| Motor Control | Robotics, physical automation, motion planning |

The first five types (Language, Decision-Making, Engagement, Learning, Creativity) relate to high-level cognition and are associated with labor augmentation. The remaining two (Perception, Motor Control) relate to low-level cognition and are associated with labor displacement. See Section 2 of the paper for the full theoretical framework and Section 3.2 for the LLM-based classification methodology.

---

## Key Variables

| Variable | Description |
|---|---|
| `patent_id` | USPTO patent grant number |
| `app_year` | Patent application year |
| `grant_year` | Patent grant year |
| `ai_type` | AI functional category (1–7; see typology above) |
| `ai_type_label` | AI functional category label (e.g., `Language`, `Perception`) |
| `augmenting` | =1 if patent belongs to an augmenting type (high-level cognition) |
| `displacing` | =1 if patent belongs to a displacing type (low-level cognition) |

---

## Data Notes

- Analysis uses patent **application year** rather than grant year as the primary event date.
- AI classification is performed at the patent level using LLMs applied to full patent text (title, abstract, and claims).
- The dataset covers utility patents from the USPTO Bulk Data Storage System (BDSS).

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
