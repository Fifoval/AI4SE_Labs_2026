# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: a nice diverse choice of prompts and comparison; look up think tags for alternative way to make the model reason

## Task 2
- Awarded: 1b
- Commentary: report and visualisations are nicely detailed; the unsolvable case (line 67) was correctly identified; apparently the model/agent is a powerhouse; a violin plot of inference times might have been nice

## Task 3
- Awarded: 1b
- Commentary: mention of single run not being necessarilly relevant is nice; the metric is a good economic navigation - once we identify all configuarions that are accurate enough, COT can help us choose the most economical one

## Task 4
- Awarded: 2b
- Commentary: good analysis, with nice visualisations and discussion of limitations; I appreciate the extra model comparison; for statistical tests, consider also enlisting parametric tests

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: nice that you organize code into several files; great that you use cache, including the rationale and run-time comparison; cool that you recognize deterministically performable steps and semantic-related steps to be delegated to LLMs; TF-IDF-based conflict/duplicate/... detection is a great idea; deterministic priority detection really stands out; merging over discarding duplicates is a nice touch; grouping candidates, splitting if a group is large, and the glossary for consistency, icluding the paralelism form a cool mechanism together; the design decisions in report are very good and much appreciated; the results and limitations section at the end of the document are very good; did you actually hand-pick all 55 requirements by hand? that level of dedication is rare, and this is how prototypes should ideally be validated; 'Model na embeddingy nie je medzi povolenými modelmi' - it was originally presumed no one would need, you could always use a small local embedder, but I understand this reasoning, it is a very nice idea to use and I will enable this in further iterations/assignments of this course, thank you; 'shortness' of blacklist in your case is reflective of your network dismissing non-sensical items right away, whereas some approaches identify anything as a candidate, then later dismiss it - you approach's upside is less token consumption and inference time, the other approach's upside is transparency and easier auditing if intermediate results are persisted in files; authority is a nice, unique touch - concrete values can be calibrated across a few corpora or by an expert, and then it can serve as a very useful tool for weighing findings e.g. in case of conflicts; nice use of concurrency, batching, iteration cap; careful about restricting input file extensions - you might miss important documents in a different corpus; deterministic, heuristical priority detection is nice (maybe I duplicate this remark, first I look into report then into code, so sorry if this happens); some extra features of the output document I'd like to highlight - AI generation remark, glossary, priority evidence, quotation of source documents, grouping into areas (this should also be a field of requirements, because when I look a specific requirement, I have to scroll upwards to learn its area, and I might miss a heading), careful about including category in ID - it makes it difficult to move an item to different area during audit, reverse traceability matrix is nice, as are open issues and generation report
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: you followed a very nice clear structure - comprehensive requirement analysis, architectural drafts, and then comprehenive detailed comparison; you went into impressive depth when inquiring about details of architectures, my fave is the edge case of seasonal spike in users; careful about drowning in details (too early) - they may help you validate the proposed architecture(s), but with too many, you may lose the overall vision

## Task 2
- Awarded: 1.5b
- Commentary: nice inquisitive re-iterations on the ADR; I appreciate the discussion on concrete ADR formats; highly structured and detailed, love the inclusion of TLDR, the decision is adequately explicitly justified; very good tracing of different artifacts; extra sections like Confirmation and Related Decisions are great additions

## Task 3
- Awarded: 2b
- Commentary: again, the report is very structured and detailed; when employing a skill, you should be able to avoid many hurdles and obstacles encountered on the first try of a task; in your case, the model reasoned longer, performed more actions, so absolute time is worse; you mention asking a lot of questions on the run with skill, therefore you wrote same/higher amount of prompts - in this case, I take it you interacted with LLM the same but about more useful and interesting topics? if so, that seems like an improvement, right?; the count of words typed by you is the selling point here - you had to spend much less effort doing obvious stuff; great that you identified two atomic activities, hence making two skills rather than one; also great that you feature extra files for them - they could also be runnable codes and stuff like that; the described workflows are nicely detailed, checklists and quality controls are defined in additional files; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on