# Verified basis and scope

Russian sources were checked on 2026-10-09. English sources were rechecked on 2026-10-21.
Recheck the edition when a task needs formal standard compliance.

## Russian: UTR

[ГОСТ Р 58049-2017, official Rosstandart record](https://protect.gost.ru/gost/details/4183a5cf-a3af-4e95-97bd-c7bb4bb27063)
identifies the aviation operational-documentation translation standard and showed
it as active. The developer is the Zhukovsky Institute with EGO Translating.

[Full standard text, mirror of the Standartinform 2018 publication](https://meganorm.ru/mega_doc/norm/gost-r_gosudarstvennyj-standart/12/gost_r_58049-2017_natsionalnyy_standart_rossiyskoy.html)
is a primary-document reproduction, not an official hosting service.

Relevant provisions, paraphrased:

- Sections 8.1.3–8.1.10: project terminology bases and agreed glossaries.
- Sections 8.2.3.3–8.2.3.14: direct constructions, active verbs, consistent terms,
  no figurative language or slang, and simpler syntax where meaning permits.
- Sections 8.2.5.1–8.2.5.3: recommend at most 20 words and one command per
  instruction sentence; commands use the plural imperative. Simultaneous actions
  may share a sentence.
- Sections 8.2.6.1–8.2.6.2: recommend at most 20 words in descriptive sentences
  and six sentences per paragraph. One topic per paragraph. Single-sentence
  paragraphs are discouraged more than once in ten paragraphs.

The standard mixes requirements and recommendations. Do not represent every
recommendation as a GOST prohibition. It does not provide a universal approved
Russian general-word dictionary. The English dictionary cannot govern Russian.

## English: ASD-STE100

The official [download page](https://www.asd-ste100.org/STE_downloads.html),
[Issue 9 PDF](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf), and
[FAQ](https://www.asd-ste100.org/STE_faq.html) identify Issue 9, dated 2025-01-15.
Official-domain search excerpts were available during the recheck. Direct retrieval returned HTTP 403.
Do not claim a full dictionary audit or a complete review of every rule from this research.

The standard combines writing rules with a controlled dictionary. General words
are constrained by approved sense and part of speech. Technical names and verbs
have separate admission rules. Procedures use the imperative, active voice,
and at most 20 words per sentence. Descriptions permit at most 25 words. Passive
voice is narrowly allowed in descriptions when the actor is unknown.

### Karpathy's prompt recommendation

Karpathy recommends asking an LLM to explain a topic in ASD-STE100.
He also describes a softer request: 80% of the way to ASD-STE100.
The [original post](https://x.com/karpathy/status/2105819303471976479) is dated 2026-10-02.
Direct access returned HTTP 403 during this check.
The [post reproduction](https://twiscan.com/en/x/karpathy/2105819303471976479) contains the text.
Use the ASD standard for writing rules. Use the post only as the source of the prompt recommendation.

## This skill's adaptation

UTR and STE are distinct. The user's conversational profile draws on both;
it does not translate the English dictionary into Russian.

At 100%, the skill makes the Russian 20-word recommendation a local hard rule
for ordinary prose. Short paragraphs, chat formatting, persistent activation,
and percentage bands are local choices. Exact material stays unchanged.

100% means strict application of this profile, not certification of complete
GOST or ASD-STE100 compliance. Do not repeat that limitation in every answer.
If formal compliance is explicitly requested, verify the full applicable
standard, its scope, vocabulary, and project terminology before making a claim.
