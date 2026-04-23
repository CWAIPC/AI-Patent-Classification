# AI Patent Classification Data

This repository provides the AI patent classification dataset for:

> Chen, M.A. and Wang, J. (2026). *Displacement Versus Augmentation: The Effects of AI on Employment Dynamics and Firm Value*. Working paper. Available at SSRN: https://ssrn.com/abstract=5246388

---

## Dataset Description

We apply large language models (LLMs) to the full text of U.S. patent applications and grants from the USPTO Bulk Data Storage System (BDSS) to identify and classify AI-related patents filed by U.S. public firms between **2007 and 2023**. Each AI patent is assigned to one of **seven functional categories** based on the type of cognitive task it performs.

The sample covers **2,307 unique U.S. firms** in CRSP/Compustat that filed **1,562,529 patent applications** from 2007–2023, of which **1,253,239 were granted** by the end of 2023.

---

## AI Patent Typology

Patents are classified into seven functional types, grouped into two broad cognitive categories:

| Category | Type | Description |
|---|---|---|
| **Augmenting** (high-level cognition) | Language | Natural language processing, speech recognition, text generation |
| | Decision-Making | Reasoning, planning, optimization, autonomous decision systems |
| | Engagement | Human–computer interaction, personalization, recommendation |
| | Learning | Machine learning, model training, adaptive systems |
| | Creativity | Generative AI, design, synthesis of novel content |
| **Displacing** (low-level cognition) | Perception | Computer vision, image/audio recognition, sensing |
| | Motor Control | Robotics, physical automation, motion planning |

Augmenting AI innovations are associated with increased demand for labor; displacing AI innovations are associated with workforce reduction. See Section 2 of the paper for the full theoretical framework and Section 3.2 for the LLM-based classification methodology.

---

## Key Variables

| Variable | Description |
|---|---|
| `patent_id` | USPTO patent grant number |
| `permno` | CRSP PERMNO firm identifier |
| `permco` | CRSP PERMCO firm identifier |
| `app_year` | Patent application year |
| `grant_year` | Patent grant year |
| `ai_type` | AI functional category (1–7; see typology above) |
| `ai_type_label` | AI functional category label (e.g., `Language`, `Perception`) |
| `augmenting` | =1 if patent belongs to an augmenting type |
| `displacing` | =1 if patent belongs to a displacing type |

---

## Data Notes

- Patent–firm matching follows Kogan, Papanikolaou, Seru, and Stoffman (2017), henceforth KPSS, using their linking data between USPTO grant numbers and CRSP PERMNO/PERMCO identifiers.
- Analysis uses patent **application year** rather than grant year as the primary event date.
- AI classification is performed at the patent level using LLMs applied to full patent text (title, abstract, and claims).
- The sample is restricted to utility patents with available examiner information filed by firms in the CRSP/Compustat merged database.

---

## How to Cite

If you use this dataset, please cite:

```bibtex
@unpublished{ChenWang2026,
  author  = {Chen, Mark A. and Wang, Joanna},
  title   = {Displacement Versus Augmentation: The Effects of {AI} on Employment Dynamics and Firm Value},
  note    = {Working paper. Available at SSRN: https://ssrn.com/abstract=5246388}
  year    = {2026},
}
```

---

## Contact

For questions about the data, please contact:

- Mark A. Chen — Georgia Institute of Technology
- Joanna Wang — Peking University HSBC Business School
