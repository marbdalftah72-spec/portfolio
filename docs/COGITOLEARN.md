# CogitoLearn — Talking Avatar with a Retrieval-Grounded Assistant

![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

CogitoLearn is a team graduation project: a talking character displayed on a
Pepper's-ghost pyramid placed over a tablet or phone screen, backed by a
chatbot assistant. The physical display turns a flat chat window into a
character that appears to stand in front of the learner, while the software
core answers questions from course material.

- **Live avatar page:** https://marbdalftah72-spec.github.io/ele261-workbench/cogitolearn/avatar.html
- **Portfolio:** https://marbdalftah72-spec.github.io/portfolio/

## How it is put together

| Layer | Role |
|---|---|
| Display | Pepper's-ghost pyramid over a tablet/phone screen; the avatar is rendered against a dark background so the reflection reads as a hologram-style character. |
| Front end | HTML, CSS and JavaScript avatar page: character rendering, mouth movement while speaking, voice input controls, and the on-screen transcript. |
| Assistant core | A chatbot brain built by the team, with retrieval-augmented generation (RAG) over lecture material so answers are grounded in the course content instead of free-form generation. |
| Voice loop | Speech in, then voice **and** text out in the same language as the question, with follow-up questions supported in the same session. |
| File questions | Uploaded files are answered from their own contents, so a learner can ask about a specific document rather than only the general course corpus. |

## Interaction flow

1. The learner asks a question by voice (or text) on the avatar page.
2. The assistant retrieves the relevant passages from the lecture material.
3. The answer is generated from those passages, spoken by the avatar, and
   shown as text at the same time.
4. The learner can ask a follow-up without restarting the session.

## Design goals

- One fixed voice for the character, so the persona stays consistent.
- Mouth movement only while the avatar is actually speaking.
- Answers tied to retrieved course material, with the transcript visible so
  the learner can re-read what was said.
- The same page works on a phone or tablet under the pyramid, with no
  install step.

## Status

CogitoLearn is an actively developed team project. This page documents the
architecture and interaction design; it deliberately makes no latency or
accuracy claims, because those depend on the device, network and model
endpoint used in a given session. Try the live avatar page above to see the
current build.
