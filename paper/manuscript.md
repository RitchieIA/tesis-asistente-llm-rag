---
title: "Grounding Large Language Models in Company Knowledge, Deterministic Tools and Design Rules to Generate Video Surveillance Proposals: A Design Science Study in a Small Security Integrator"
lang: en-US
---

::: {custom-style="Author List"}
Richar Quispe Curampa^1\*^, Luis Antonio Bravo Roldan^1^
:::

^1^Graduate Unit, Faculty of Systems Engineering and Informatics, Universidad Nacional Mayor de San Marcos, Lima, Peru

\* **Correspondence:**\
Richar Quispe Curampa\
richar.quispec@unmsm.edu.pe

::: {custom-style="Author List"}
Keywords: large language models, retrieval-augmented generation, tool use, neuro-symbolic validation, quotation, bill of materials, video surveillance, design science research
:::

**Number of words:** 3,410 (main text, excluding abstract, section titles, captions, statements and references). **Number of figures:** 1. **Number of tables:** 4.

::: {custom-style="Author List"}
Abstract
:::

**Introduction:** Small security integrators prepare every technical-economic proposal for a video surveillance system by hand. A specialist interprets the client's request, selects cameras and recorders, sizes storage, bandwidth and Power-over-Ethernet, builds the bill of materials and prices it with local costs. The process is slow, depends on very few experts and is prone to omissions. Vendor design tools start from a floor plan and a single catalog, and large language models are known to miscalculate prices and violate configuration constraints. **Methods:** Following Design Science Research, we designed an assistant that separates four concerns: a language model that parses the requirement and drafts the design; retrieval-augmented generation over the integrator's catalog, datasheets, more than thirty past proposals (2022–2026) and dated price lists; deterministic tools that perform every calculation; and a rule validator that rejects incompatible configurations and returns violations to the model. The assistant is evaluated in a Hikvision integrator in Cusco, Peru, against the manual process and two ablated configurations (language model only; language model with retrieval but without tools and rules). Outcomes are completeness, preparation time, item-level precision, recall and F1 of the bill of materials, mean absolute percentage error of the quoted amount, and user acceptance under the Technology Acceptance Model. **Results:** [PENDING: main quantitative results once the baseline and the experiment are completed.] **Discussion:** [PENDING: whether the hypotheses were supported.] The study contributes an evaluation protocol for quotation assistants that can be reused in other technical sales domains, and evidence on grounding language models for small firms in an emerging economy.

# Introduction

Video surveillance over Internet Protocol (IP) is one of the most demanded technology services among households, shops, hotels, public institutions and companies in Peru and in Latin America in general. An IP system combines cameras, network video recorders (NVRs), hard disks, PoE switches, structured cabling and video management software, and each project must combine these components in a technically compatible way and at a competitive price. Before an integrator wins a project it must deliver a technical-economic proposal: a document that describes the solution, lists the equipment and materials, justifies storage and network sizing, and quotes the total amount.

In small integrators this proposal is prepared manually. A specialist interprets the client's request, often a short message or the notes of a site visit; chooses the camera type for each point according to its purpose; computes storage, bandwidth and the PoE budget; writes the bill of materials (BOM); and prices it with supplier lists that change every year and with local labor and cabling costs. In the integrator studied here, a Hikvision partner located in the Sacred Valley of Cusco, a review of the proposals issued between 2022 and 2026 shows how much the outcome depends on expert judgment. For the same request from a petrol station, the specialist prepared a basic alternative that used a motorized varifocal camera to view license plates and an advanced alternative in which a single automatic number-plate recognition (ANPR) camera accounted for 41% of the project value. Field work also shows the cost of incomplete proposals: systems installed without enough PoE capacity, surge protection or certified materials fail soon after installation.

Manufacturers have started to offer design tools. In 2026 Hikvision released a designer within its partner platform that turns a floor plan into a virtual site, lets the user place the brand's cameras and produces a quotation (Hikvision, 2026). Such tools, however, start from a plan that already exists, are limited to one catalog and do not include the integrator's local labor, cabling, margins or its own design rules. The step before (interpreting a request written in natural language) and the step after (producing a complete and verifiable proposal) remain manual.

Large language models (LLMs) can generate technical and commercial documents, and retrieval-augmented generation (RAG) lets them answer from an organization's own documents (Lewis et al., 2020; Gao et al., 2023). RAG over historical documents has been used to generate tender documents (Zhao and Li, 2024), and multi-agent LLM assistants have been used to support B2B quoting (Liu and Du, 2026). At the same time, general-purpose LLMs make significant errors in cost estimation when they lack domain knowledge (Wu et al., 2025), and LLM-only product configurators fail syntactic, semantic and manufacturability requirements unless a rule engine constrains their output (Valerio et al., 2026). These two lines of work suggest a design in which the LLM is responsible for language and judgment, the company's documents provide the knowledge, and calculations and compatibility checks are delegated to deterministic code. To our knowledge, no study has built and evaluated such an assistant for video surveillance proposals, nor for small security integrators in Peru.

This article reports the design and evaluation of that assistant following the Design Science Research Methodology (Peffers et al., 2007). We ask: (RQ1) what architecture, combining an LLM, RAG, calculation tools and compatibility rules, can produce complete technical-economic proposals from a client's requirement; (RQ2) to what extent does the assistant reduce preparation time compared with the manual process; (RQ3) how accurate is the generated BOM compared with the specialist's, and does retrieval improve it; (RQ4) how large is the error of the quoted amount compared with the approved proposal; and (RQ5) how do technical and commercial staff accept the assistant. The contributions are (i) an artifact whose architecture separates neural and symbolic responsibilities for quotation in a domain not studied before; (ii) a reproducible evaluation protocol that combines time, item-level F1, MAPE and the Technology Acceptance Model (TAM); and (iii) empirical evidence from a small firm in an emerging economy, a setting under-represented in the literature on generative AI adoption.

# Related Work

## LLMs for quotations and proposals

Liu and Du (2026) built LoMASA, a local multi-agent sales assistant for B2B quoting in which a 35-billion-parameter model makes each decision and estimates its confidence, and a second model drafts replies under uncertainty. All prices, margins and options are computed by code rather than by the LLM. In 500 simulated episodes with 1,512 decisions, the salesperson had to decide only 19.5% of cases, 38% were resolved automatically with an accuracy of 0.894, matching a rule-based baseline, and minimum-margin violations fell from 4.53% to 2.61%. Zhao and Li (2024) proposed a framework that retrieves similar historical tender templates, fills their fields with interactive agents and queries a procurement knowledge base built with GraphRAG; on 1,406 medical-sector tender documents it scored 77.74 against 12.55 for the LLM without the framework. Both studies support reusing the organization's historical documents and keeping arithmetic out of the LLM.

## LLMs for product configuration and technical estimation

Valerio et al. (2026) analyzed LLM-based configuration of industrial products at Siemens and found that LLM-only configurators did not meet syntactic, semantic or manufacturability requirements. Among three neuro-symbolic strategies, hybrid inference, in which a rule engine constrains the LLM's output, was the most mature because it needs no retraining and guarantees validity by construction. Wu et al. (2025) introduced CEQuest, a benchmark for construction estimation, and showed that five current LLMs, including GPT-4.1 and Llama 3.3, still have substantial room for improvement and need domain-specific knowledge. In architectural design, Text2BIM uses four LLM agents and a rule-based checker that drives iterative corrections, reaching an average rule-compliance rate above 0.95 for most configurations (Du et al., 2024), and a domain-adapted 14-billion-parameter model fine-tuned with LoRA improved by 21% over its base model on BIM design tasks (Lin et al., 2026). The common lesson is that LLMs need either domain knowledge or explicit verification, and preferably both.

## RAG over technical documentation

Soman and Roychowdhury (2024) observed that long chunks reduce the reliability of embeddings for technical documents, that sentence-level retrieval improves context and that separating glossary terms from definitions improves retrieval. Golden-Retriever identifies jargon in the query, resolves it with a dictionary and rewrites the question before retrieval, outperforming the LLM without retrieval by 57.3% and standard RAG by 35.0% on average across six industrial domains (An et al., 2024). Hasan et al. (2025) built five RAG systems for different domains and, in a study with 100 participants, found that document quality, chunk size and the presentation of sources influence both answer quality and user trust. Product datasheets and proposals in video surveillance are dense in model codes and abbreviations (for example NVR, PoE, H.265, WDR, DORI), which motivates the chunking and glossary choices described in Section 3.3.

## Camera placement and vendor tools

The optimal placement of cameras has been formulated as a coverage problem and solved with binary integer programming and heuristics (Hörster and Lienhart, 2006) and, more recently, with budget-constrained maximum-coverage formulations and adaptive sampling (Kumar et al., 2024). Commercial tools now combine placement on a floor plan with quotation (Hikvision, 2026). Our work is complementary: it starts from the natural-language requirement, without a plan, and ends with a complete, locally priced proposal; geometric placement is out of scope.

## Productivity effects of generative AI

In a field study with 5,172 customer-support agents, access to a generative AI assistant raised productivity by 15%, with larger gains for less experienced workers (Brynjolfsson et al., 2025). In a controlled experiment with professional writing tasks, ChatGPT reduced completion time by about 40% and raised quality by 18% (Noy and Zhang, 2023). These results motivate our time hypothesis, but they concern text-centerd tasks; proposal preparation additionally requires correct technical choices and arithmetic.

## Research gap

Table 1 summarizes the closest studies. Prior work shows that (i) LLMs grounded in an organization's historical documents produce better commercial and technical documents than an isolated LLM; (ii) LLMs are unreliable for pricing and compatibility, which should be delegated to code and rules; and (iii) generative AI can reduce the time of professional writing. No study has integrated these elements to generate technical-economic proposals for video surveillance, and no study has evaluated such an assistant in a small integrator in Peru or comparable emerging markets.

# Materials and methods

## Research design

We follow the six activities of the Design Science Research Methodology (Peffers et al., 2007), summarized in Table 2. The artifact is the assistant; its utility is demonstrated on real cases (proposition P1) and evaluated experimentally against four hypotheses (Table 3). The success thresholds in Table 3 were set before data collection and are preliminary: [PENDING: adjust thresholds with the advisor after the baseline of the manual process is measured].

## Case setting

The case is a micro-enterprise that designs, sells and installs Hikvision video surveillance systems in the province of Urubamba, Cusco, Peru. Its projects range from small kits for homes and shops to hotels with wireless links and towers, condominiums with fiber-optic backbones, and a municipal system with pan-tilt-zoom (PTZ) nodes. The first author is the company's specialist and holds the Hikvision Certified Security Associate (HCSA-Security) certification. The company keeps more than thirty proposals issued between 2022 and 2026, together with supplier price lists for the same period, which form the assistant's knowledge base. [PENDING: baseline of the manual process: number of proposals per month, mean preparation time in hours, share of proposals that needed corrections, and conversion rate.]

## Artifact design

### Design requirements

From the problem analysis we derived five design requirements: (DR1) accept a requirement written in Spanish natural language, with missing or ambiguous information; (DR2) ground every equipment choice in the integrator's catalog and past proposals, and every price in a dated price list; (DR3) compute storage, bandwidth, PoE and amounts deterministically; (DR4) guarantee that the delivered configuration satisfies explicit compatibility rules; and (DR5) produce a proposal in the company's format that a specialist can review and edit before sending.

### Architecture

Figure 1 shows the architecture. It has six components.

1. **Requirement intake.** The input is the client's request as free text (a message, e-mail or site-visit notes).
2. **Requirement parser (LLM).** The LLM converts the text into a structured specification validated against a JSON schema: sites, surveillance points, the purpose of each point expressed as a DORI level (detection, observation, recognition, identification; IEC 62676-4), indoor or outdoor conditions, recording hours per day, retention days, existing infrastructure and connectivity. When a mandatory field is missing, the parser either asks the user or applies a documented default and flags it in the proposal.
3. **Design agent (LLM).** Following the ReAct pattern (Yao et al., 2023), the agent alternates reasoning steps with actions: it retrieves analogous past proposals and candidate products, proposes a draft BOM, calls the calculation tools and revises the draft when the validator reports violations, up to a fixed number of iterations.
4. **Deterministic tools.** Functions compute storage, bandwidth, PoE budget, cable lengths and prices (Equations 1–4). The LLM never produces a number that appears in the quotation.
5. **Rule validator.** A rule engine checks the draft against compatibility constraints: NVR channels and incoming bandwidth, number of disk bays and maximum capacity per bay, switch ports and PoE budget, the 90 m limit of a twisted-pair channel, the presence of mandatory accessories (disks, mounts, surge protection, UPS) and that every item exists in the catalog with a valid price. Violations are returned to the agent as structured messages, implementing the hybrid neuro-symbolic inference recommended by Valerio et al. (2026).
6. **Proposal generator.** A template produces the technical description, the BOM, the sizing calculations and the quotation in the company's format, with links to the retrieved sources. A specialist reviews it before it reaches the client.

### Knowledge base

The knowledge base contains four collections: (a) product datasheets and the catalog, one record per model with structured attributes (resolution, lens, bit rate, PoE class and consumption, NVR channels and bandwidth); (b) past proposals, segmented into requirement, design rationale, BOM and quotation; (c) price lists with the date from which each price is valid, so that a proposal is priced with the list in force on its date; and (d) design guides and a glossary of domain terms and model codes. Following Soman and Roychowdhury (2024) and An et al. (2024), structured records are indexed as short chunks, the glossary is indexed separately and the query is expanded with glossary terms before retrieval. [PENDING: embedding model, vector store, chunk size and top-k actually used.]

### Calculations

Storage in terabytes for a system of *N* cameras is computed as

$$S_{\text{TB}} = \sum_{i=1}^{N} \frac{b_i \cdot 3600 \cdot h_i \cdot d_i}{8 \times 10^{6}} \qquad (1)$$

where $b_i$ is the bit rate of camera *i* in Mbps, $h_i$ the recording hours per day and $d_i$ the retention days. The bit rate depends on resolution, frame rate and codec; H.265 reduces it relative to H.264 at equivalent quality (Sullivan et al., 2012). Reference bit rates for fixed cameras are taken from the manufacturer's network design guide (approximately 2 Mbps at 720p, 3 Mbps at 1080p, 4 Mbps at 3 MP and 6 Mbps at 5 MP; Hikvision, n.d.), and PTZ cameras are assigned higher values.

The incoming bandwidth of the recorder and the PoE budget of each switch must satisfy

$$\sum_{i \in \text{NVR}} b_i \le B_{\text{NVR}}, \qquad \sum_{i \in \text{SW}_k} p_i \le P_{\text{SW}_k} \qquad (2)$$

where $B_{\text{NVR}}$ is the recorder's maximum incoming bandwidth, $p_i$ the consumption of camera *i* and $P_{\text{SW}_k}$ the PoE budget of switch *k*.

The quoted amount is

$$A = \Big(\sum_{j} q_j \, u_j(t) + L + C\Big)(1 + m)(1 + \tau) \qquad (3)$$

where $q_j$ is the quantity of item *j*, $u_j(t)$ its unit price in the list valid at date *t*, $L$ the labor cost (per installation point), $C$ the cabling and materials cost, $m$ the margin and $\tau$ the general sales tax (IGV, 18% in Peru). [PENDING: confirm with the company how margin and labor are actually applied, and adjust Equation 3.]

## Evaluation

### Test set

Each historical proposal is turned into a test case with three elements: the original requirement text (or, when it was not recorded, a reconstruction written from the site-visit notes and validated by the specialist), the specialist's BOM as reference, and the amount of the approved proposal. Client names, addresses and any personal data are removed. To avoid leakage, a leave-one-out protocol removes the proposal under test, and any proposal for the same client, from the retrieval index before the case is run, and the case is priced with the price list in force on its original date. [PENDING: final number of test cases and their distribution by project type and size.]

### Configurations compared

We compare four conditions: **C0**, the manual process carried out by the specialist; **C1**, the LLM alone, with the same prompt but without retrieval, tools or rules; **C2**, the LLM with RAG but without tools or rules; and **C3**, the full assistant. C1 and C2 isolate the contribution of retrieval and of the symbolic components. All automatic configurations use the same LLM, temperature 0 and a fixed random seed where the provider allows it; each case is run [PENDING: number] times to estimate variability.

### Metrics

*Completeness* is the share of cases in which the output contains a BOM, the sizing calculations and a quotation. *Preparation time* is measured from receiving the requirement to obtaining a proposal ready to send, including the specialist's review in C3. *BOM accuracy* compares each generated item with the reference list: an item is a true positive when it has the same category and either the same model or a model the specialist judges equivalent in function and specifications. Precision *P*, recall *R* and

$$F_1 = \frac{2PR}{P+R} \qquad (4)$$

are computed per case and micro-averaged. *Amount error* is

$$\text{MAPE} = \frac{100}{n} \sum_{i=1}^{n} \left| \frac{A_i - F_i}{A_i} \right| \qquad (5)$$

where $A_i$ is the approved amount and $F_i$ the generated amount. We also report the *rule-violation rate* of each configuration before validation and the RAGAS faithfulness, answer relevance and context relevance of the retrieval component (Es et al., 2023). *Acceptance* is measured with a five-point Likert questionnaire adapted from the perceived usefulness and perceived ease of use scales of the Technology Acceptance Model (Davis, 1989). [PENDING: final questionnaire items and their reliability (Cronbach's alpha).]

### Procedure and statistical analysis

Preparation time is measured in a within-subject design: each participant prepares a set of proposals manually and another set with the assistant, with case sets and order counterbalanced. [PENDING: number and profile of participants (technical and commercial staff) and number of cases per participant.] Because samples are small and differences need not be normal, paired differences are tested with the Wilcoxon signed-rank test and reported with the effect size *r* and 95% bootstrap confidence intervals; the same test compares F1 between C3 and C1 across cases. The significance level is 0.05. To limit evaluator bias, because the first author is also the reference specialist, item equivalences are double-coded by a second certified technician and agreement is reported with Cohen's kappa. [PENDING: name or profile of the second evaluator.]

## Implementation

[PENDING: LLM and version, embedding model, vector store, orchestration framework, hardware, and the commit of the repository used in the experiments.] The source code is available in the project repository (see Data Availability Statement).

## Ethics statement

The study involving human participants (technical and commercial staff of the integrator) will be conducted in accordance with local legislation and institutional requirements, and participants will provide written informed consent. [PENDING: name of the ethics committee and approval number, or the statement that ethical review was not required, according to the university's requirements.] Historical proposals are anonymized before indexing, and no client data, original quotations or supplier price lists are published.

# Results

> **[PENDING: this section will be written once the baseline and the experiments are completed. No results are reported in this draft.]**

## Demonstration of the artifact (P1)

[PENDING: describe one or two anonymized end-to-end cases, from requirement text to proposal, and report completeness across all test cases.]

## Preparation time (HE1)

[PENDING: mean and median time for C0 and C3, reduction in percent, Wilcoxon test, effect size and confidence interval.]

## Bill of materials accuracy (HE2)

[PENDING: precision, recall and F1 for C1, C2 and C3 (Table 4); comparison between C3 and C1; analysis of the most frequent omissions and substitutions.]

## Quoted amount error (HE3)

[PENDING: MAPE for C1, C2 and C3 (Table 4); error by project size.]

## Rule violations and retrieval quality

[PENDING: share of drafts with at least one violation before validation, by rule type; number of agent iterations; RAGAS scores.]

## User acceptance (HE4)

[PENDING: mean scores for perceived usefulness and perceived ease of use, reliability, and participants' comments.]

# Discussion

[PENDING: this section must be revised against the actual results. The paragraphs below set out the points to be discussed.]

The design separates what LLMs do well, interpreting ambiguous requests and choosing among plausible options by analogy with past cases, from what they do poorly, arithmetic and guaranteeing constraints. The comparison between C1, C2 and C3 is intended to show how much of the final quality comes from retrieval of company knowledge and how much from the symbolic components, extending to video surveillance the observations of Valerio et al. (2026) in industrial configuration and of Liu and Du (2026) in B2B quoting. If the time reduction is confirmed, the result would add to the evidence of Noy and Zhang (2023) and Brynjolfsson et al. (2025) for a task that, unlike writing or customer support, mixes text with technical design and pricing.

The assistant is complementary to vendor tools. Placement on a floor plan remains with the manufacturer's designer, whereas the assistant covers the request-to-proposal path with the integrator's own costs and rules. For micro and small integrators, which often depend on one or two specialists, the main practical value may lie less in speed than in consistency: fewer forgotten disks, PoE ports or surge protectors, and a way to transfer the specialist's experience to newer staff, as Brynjolfsson et al. (2025) observed for less experienced workers.

### Limitations and threats to validity

The study is a single case in one company and one brand, with a small number of historical proposals, which limits generalization. The first author is both the designer of the artifact and the reference specialist; double coding by a second technician mitigates but does not remove this bias. Approved amounts reflect commercial negotiation as well as design, so MAPE mixes both sources of variation. Reconstructed requirement texts may be cleaner than real requests. LLM outputs are not fully deterministic, and results depend on the model version. Prices change over time; the use of dated price lists controls this within the study but not in later use. [PENDING: add any limitation observed during the experiment.]

# Conclusion

[PENDING: provisional conclusion, to be rewritten with the results.] This study designs an LLM-based assistant that turns a client's natural-language requirement into a complete technical-economic proposal for a video surveillance system, grounding the model in the integrator's own knowledge and delegating calculations and compatibility to deterministic tools and rules. It also proposes an evaluation protocol based on completeness, time, item-level F1, MAPE and technology acceptance that can be reused for quotation assistants in other technical domains. Future work includes extending the approach to other brands and integrators in the region, integrating camera placement on floor plans, and studying its effect on the conversion of proposals into sales.

# Conflict of Interest

RQC owns the security integrator in which the assistant is evaluated and acts as its reference specialist. [PENDING: confirm the exact relationship with the company.] The remaining author declares that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest. Hikvision had no role in the study.

# Author Contributions

RQC: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Visualization, Writing – original draft. LABR: Methodology, Supervision, Validation, Writing – review & editing. Both authors agree to be accountable for the content of the work.

# Funding

[PENDING: confirm.] The authors declare that no financial support was received for the research, authorship, and/or publication of this article.

# Acknowledgments

[PENDING: staff who took part in the evaluation and the second evaluator.]

# Generative AI Statement

The authors declare that generative AI was used in the preparation of this manuscript. Claude Opus 5.5 (Anthropic, https://claude.ai) was used to draft and edit the text of the manuscript from the authors' thesis project and to generate Figure 1 from the authors' description of the architecture. The authors reviewed, edited and take full responsibility for the content. The large language model used inside the evaluated assistant is described in Section 3.5.

# References

An, Z., Ding, X., Fu, Y.-C., Chu, C.-C., Li, Y., and Du, W. (2024). Golden-Retriever: high-fidelity agentic retrieval augmented generation for industrial knowledge base. *arXiv* 2408.00798. doi: 10.48550/arXiv.2408.00798

Brynjolfsson, E., Li, D., and Raymond, L. (2025). Generative AI at work. *Q. J. Econ.* 140, 889–942. doi: 10.1093/qje/qjae044

Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Q.* 13, 319–340. doi: 10.2307/249008

Du, C., Esser, S., Nousias, S., and Borrmann, A. (2024). Text2BIM: generating building models using a large language model-based multi-agent framework. *arXiv* 2408.08054. doi: 10.48550/arXiv.2408.08054

Es, S., James, J., Espinosa-Anke, L., and Schockaert, S. (2023). RAGAS: automated evaluation of retrieval augmented generation. *arXiv* 2309.15217. doi: 10.48550/arXiv.2309.15217

Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., et al. (2023). Retrieval-augmented generation for large language models: a survey. *arXiv* 2312.10997. doi: 10.48550/arXiv.2312.10997

Hasan, M. T., Waseem, M., Kemell, K.-K., Khan, A. A., Saari, M., and Abrahamsson, P. (2025). "Engineering RAG systems for real-world applications: design, development, and evaluation," in *Proceedings of the Euromicro Conference on Software Engineering and Advanced Applications (SEAA 2025)*. doi: 10.48550/arXiv.2506.20869

Hikvision (2026). *Guidebook download: Streamlining video surveillance projects with Hikvision's Hik-Partner Pro Designer* [Press release]. PR Newswire, 24 March 2026.

Hikvision (n.d.). *Diseño de red Hikvision: dimensionamiento y criterio de red para sistemas analógico e IP* [Technical guide].

Hörster, E., and Lienhart, R. (2006). *On the optimal placement of multiple visual sensors*. Technical Report 2006-18. Augsburg: Universität Augsburg.

Huang, L., Yu, W., Ma, W., Zhong, W., Feng, Z., Wang, H., et al. (2025). A survey on hallucination in large language models: principles, taxonomy, challenges, and open questions. *ACM Trans. Inf. Syst.* 43, 1–55. doi: 10.1145/3703155

Kumar, Y., Bollapragada, R., and Leibowicz, B. D. (2024). Efficient mathematical programming formulation and algorithmic framework for optimal camera placement. *arXiv* 2411.17942. doi: 10.48550/arXiv.2411.17942

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., et al. (2020). "Retrieval-augmented generation for knowledge-intensive NLP tasks," in *Advances in Neural Information Processing Systems 33*, 9459–9474.

Lin, J.-R., Cai, Y.-H., Ni, X.-R., Zhou, S., and Pan, P. (2026). Qwen-BIM: developing large language model for BIM-based design with domain-specific benchmark and dataset. *arXiv* 2602.20812. doi: 10.48550/arXiv.2602.20812

Liu, Y., and Du, X. (2026). LoMASA: a local multi-agent sales assistant with confidence-gated delegation for B2B quoting. *arXiv* 2611.11234. doi: 10.48550/arXiv.2611.11234

Noy, S., and Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science* 381, 187–192. doi: 10.1126/science.adh2586

Peffers, K., Tuunanen, T., Rothenberger, M. A., and Chatterjee, S. (2007). A design science research methodology for information systems research. *J. Manag. Inf. Syst.* 24, 45–77. doi: 10.2753/MIS0742-1222240302

Soman, S., and Roychowdhury, S. (2024). Observations on building RAG systems for technical documents. *arXiv* 2404.00657. doi: 10.48550/arXiv.2404.00657

Sullivan, G. J., Ohm, J.-R., Han, W.-J., and Wiegand, T. (2012). Overview of the High Efficiency Video Coding (HEVC) standard. *IEEE Trans. Circuits Syst. Video Technol.* 22, 1649–1668. doi: 10.1109/TCSVT.2012.2221191

Valerio, D., Kogler, P., Bischof, S., Hubauer, T., and Rangwala, H. (2026). Neuro-symbolic AI for industrial configuration. *arXiv* 2609.29947. doi: 10.48550/arXiv.2609.29947

Wu, Y., Wang, L., and Liu, R. (2025). CEQuest: benchmarking large language models for construction estimation. *arXiv* 2508.16081. doi: 10.48550/arXiv.2508.16081

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., et al. (2023). "ReAct: synergizing reasoning and acting in language models," in *International Conference on Learning Representations (ICLR 2023)*. doi: 10.48550/arXiv.2210.03629

Zhao, Y., and Li, D. (2024). A large language model-based framework for semi-structured tender document retrieval-augmented generation. *arXiv* 2410.09077. doi: 10.48550/arXiv.2410.09077

# Supplementary Material

[PENDING: the prompts of the assistant, the validation rules and the anonymized test requirements will be provided as Supplementary Material, using the Frontiers Supplementary Material template.]

# Data Availability Statement

The source code of the assistant, the calculation tools, the validation rules and the evaluation scripts are available in GitHub at https://github.com/RitchieIA/tesis-asistente-llm-rag. The historical proposals and price lists analyzed in this study cannot be shared because they contain confidential commercial information of the company and its clients. [PENDING: decide whether an anonymized or synthetic set of requirement texts and reference bills of materials will be released.]

# Figure Legends

**Figure 1.** Architecture of the assistant. Blue: neural components (LLM); green: symbolic and deterministic components; yellow: the integrator's knowledge base, from which the parser retrieves domain terms and the design agent retrieves analogous cases and products; grey: input and output. The rule validator returns violations to the design agent until the configuration is valid; a specialist reviews the proposal before it is sent.

# Tables

**Table 1.** Closest related studies and their relation to this work.

| Study | Domain | Technique | Data | Relevance to this work |
|---|---|---|---|---|
| Liu and Du (2026) | B2B quoting | Multi-agent LLM; prices computed by code | 500 simulated episodes | LLM does not compute prices |
| Zhao and Li (2024) | Tender documents | LLM + GraphRAG | 1,406 documents | Reuse of historical documents |
| Valerio et al. (2026) | Industrial configuration | LLM + rule engine (neuro-symbolic) | Internal evaluations | Rule-based validation |
| Wu et al. (2025) | Construction estimation | Benchmark of 5 LLMs | CEQuest | General LLMs are not enough |
| Du et al. (2024) | BIM design | Multi-agent LLM + rule checker | 25 instructions | From text to a verified design |
| Soman and Roychowdhury (2024) | Technical documents | RAG | Chunking experiments | Knowledge base design |
| An et al. (2024) | Industrial knowledge | Agentic RAG with jargon dictionary | 6 domains | Domain glossary |
| Hörster and Lienhart (2006); Kumar et al. (2024) | Video surveillance | Integer programming; max. coverage | Numerical experiments | Camera placement (out of scope) |
| Hikvision (2026) | Video surveillance | Floor-plan designer with quotation | Commercial tool | Starts from a plan; one catalog |
| This study | Video surveillance proposals | LLM + RAG + tools + rules | ≥30 real proposals | Requirement → complete local proposal |

**Table 2.** Design Science Research activities (Peffers et al., 2007) in this study.

| Activity | In this study |
|---|---|
| 1. Problem identification and motivation | Manual, expert-dependent proposal preparation with omissions; review of 2022–2026 proposals; baseline measurement |
| 2. Objectives of a solution | Design requirements DR1–DR5; success criteria in Table 3 |
| 3. Design and development | Architecture of Figure 1; knowledge base; tools; rules |
| 4. Demonstration | End-to-end generation of proposals for historical cases (P1) |
| 5. Evaluation | Comparison of C0–C3 on time, BOM F1, MAPE, rule violations and TAM (HE1–HE4) |
| 6. Communication | Master's thesis, this article and the open-source repository |

**Table 3.** Proposition, hypotheses and preliminary success criteria. [PENDING: thresholds to be confirmed with the advisor after the baseline.]

| Code | Statement | Success criterion |
|---|---|---|
| P1 | The architecture produces complete proposals from the client's requirement | BOM, calculations and quotation in 100% of test cases |
| HE1 | The assistant significantly reduces mean preparation time | Reduction ≥ 50% (*p* < 0.05) |
| HE2 | The generated BOM is highly accurate relative to the specialist's, and C3 outperforms C1 | Item-level F1 ≥ 0.85; significant difference in favor of C3 (*p* < 0.05) |
| HE3 | The quoted amount approximates the approved amount | MAPE < 10% |
| HE4 | Technical and commercial staff accept the assistant | Mean ≥ 4 out of 5 in perceived usefulness and ease of use |

**Table 4.** Results by configuration. [PENDING: to be completed with the experimental results.]

| Configuration | Completeness (%) | Precision | Recall | F1 | MAPE (%) | Drafts with rule violations (%) | Time (min) |
|---|---|---|---|---|---|---|---|
| C0 Manual (specialist) | — | ref. | ref. | ref. | — | — | [PENDING] |
| C1 LLM only | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
| C2 LLM + RAG | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
| C3 Full assistant | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
