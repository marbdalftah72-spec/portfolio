# Rijal al-Isnad — Arabic Narrator Mind-Map Book

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Arabic](https://img.shields.io/badge/Arabic_RTL-1F7A5C?style=flat-square&logoColor=white)

A programmatically rendered Arabic mind-map book covering **8,484 hadith
narrators** from Ibn Hajar's *Taqrib al-Tahdhib*, **16,968 pages** — two
pages per narrator: a network map page and a detailed biography page.
It is a data-engineering and Arabic document-generation project: structured
narrator records in, a complete printed-scale book out.

- Repository: https://github.com/marbdalftah72-spec/rijal-al-isnad

<a href="https://github.com/marbdalftah72-spec/rijal-al-isnad"><img src="https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=rijal-al-isnad&theme=tokyonight&hide_border=true" alt="Rijal al-Isnad repository card" /></a>

## Verified scale

| Metric | Value |
|---|---|
| Narrators covered | 8,484 |
| Pages | 16,968 (2 per narrator) |
| Production batches | 531 batches of 16 narrators, in Taqrib entry order |
| Status | Complete edition, merged December 2026 |

## What each narrator spread contains

- **Map page** — teachers (shuyukh) above, students (talamid) below, peers
  at the sides, colour-coded hearing status (ثابت / مختلف فيه / لم يدركه),
  and the narrator highlighted inside his most famous isnad chain.
- **Details page** — rank in Ibn Hajar's own wording, tabaqa, critics'
  statements quoted in full with attribution, a representative hadith,
  full teacher/student lists with hearing status, and alerts (irsal,
  tadlis, disputed hearing).

## How it was built

```mermaid
flowchart LR
    A["Classical sources<br/>Tahdhib al-Kamal + Taqrib al-Tahdhib"] --> B["Per-batch JSON<br/>16 narrators, Taqrib order"]
    B --> C["Audit record<br/>3 source links per narrator"]
    C --> D["Python renderer<br/>map page + details page"]
    D --> E["Batch PDF"]
    E --> F["Cumulative book +<br/>compressed phone edition"]
```

- Every narrator was verified against the direct pages of al-Mizzi's
  *Tahdhib al-Kamal* and Ibn Hajar's *Taqrib al-Tahdhib*, with three
  source links recorded per narrator (Accuracy Protocol v3.1).
- Pages are rendered programmatically in Python with correct Arabic
  shaping and RTL layout — no generated imagery, so Arabic names, dates
  and chains stay exact.
- Delivered batches are never modified; corrections are documented and
  applied at render level in a future edition, so the published book and
  its audit trail stay consistent.

## Accuracy rules that shaped the pipeline

1. Teachers, students, rank and tabaqa come only from direct source
   pages — never from memory or secondary summaries.
2. Critics' statements are quoted in full with attribution, or marked
   as not mentioned.
3. No hearing (sama') is claimed without a direct source page; disputed
   hearing is marked مختلف فيه with the dispute attributed.
4. A narrator whose direct source page is unreachable is deferred,
   never invented.

Topics: Arabic NLP, data engineering, document generation, knowledge
graph, isnad, hadith narrator biographies, Python, PDF generation.
