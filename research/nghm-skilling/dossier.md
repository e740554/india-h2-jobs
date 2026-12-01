# NGHM skilling audit dossier: money and targets against people trained

**Disclosure.** The India H2 Workforce Atlas (https://e740554.github.io/india-h2-jobs/) is a HyGOAT-branded open-source project built by HyGOAT and Ekavikalp Pvt Ltd. This audit uses only public official sources. It is a public-source watchdog and method demo for NGHM skilling. It is not a government forecast and not a substitute for the Atlas demand or supply model. Draft RTI questions from the working dossier are omitted here; they have not been filed.

**Status:** research dossier, not a published web page.  
**Window:** January 2023 (Mission launch) to 28 November 2026 (Asia/Calcutta).  
**Question:** Do the public money lines and the public "targets" add up against the public counts of people trained or certified?  
**Method:** follow the [One Road Two Bills](https://aiwatchdogs.in/projects/one-road-two-bills) pattern: gather leads from official documents, run a fixed arithmetic check on every published total, keep every figure linked to its source page, and retire unsourced or mis-labelled claims in a graveyard. Arithmetic is re-run in a separate calculation pass, and the State-level arithmetic is re-checked by `tests/test_nghm_skilling_data.py`. No company, client or personal data is used. Private training providers are not named. Public bodies (MNRE, MSDE, NSDC, NCVET, SCGJ, HSSC, Power and Logistics SSCs, IIT Roorkee, SECI, Lok Sabha, PIB) are named.

**Conflict-of-interest note.** This dossier is strictly neutral and uses public sources only. One demand input, the [India H2 Workforce Atlas](https://e740554.github.io/india-h2-jobs/) (GitHub [e740554/india-h2-jobs](https://github.com/e740554/india-h2-jobs), dataset v1.5.0.1, last updated September 2026, MIT licence), is a HyGOAT-branded open-source project built by HyGOAT and Ekavikalp Pvt Ltd. It is used only as a supplementary public model, not as an official government baseline, and no unpublished or company data from that project is used here.

Companion inventory with full URLs and quotations: [source-inventory.md](source-inventory.md). Chart: [charts/money-targets-demand.png](charts/money-targets-demand.png).

---

## 1. The claim in plain words

The National Green Hydrogen Mission, approved in January 2023, says India will need a skilled workforce for a new hydrogen value chain and that the production target is "likely to ... create over 6 lakh jobs" by 2030. In March 2024 MNRE sanctioned a dedicated scheme on skilling, up-skilling and re-skilling with a total outlay of **Rs. 35 crore** to FY 2029-30. By mid-to-late 2026 the Government told Parliament and the press that **8,149** candidates had been **trained** and **7,248** **certified** in hydrogen-related qualifications across 14 States and Union Territories.

This dossier tests two comparisons, using each source's own words for what "trained" means:

1. **Money versus the scheme outlay and versus people reported trained or certified.**
2. **People reported trained or certified versus the official job-creation outcome and versus public industry-demand estimates.**

It does not test placements or course relevance. Those are later tests. They need these numbers first.

---

## 2. Source register

IDs are used in the tables. Every figure in the tables points back to one of these pages.

| ID | Document | Date | URL | What it is used for |
| --- | --- | --- | --- | --- |
| S1 | NGHM Mission document, MNRE | January 2023 | [CDN PDF](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2023/01/2023012338.pdf) | Mission outlay Rs. 19,744 crore; "over 6 lakh jobs"; skilling described, no trainee target, no skilling-only budget |
| S2 | Guidelines / President's sanction, file 353/14/2024-NT | 16 Mar 2024 | [CDN PDF](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2024/03/202403161721417787.pdf) | Scheme outlay Rs. 35 crore (28 + 5 + 2); STT 200-600 hrs; RPL 30-132 hrs; age 18-45; IA "to be notified"; no trainee target |
| S3 | MNRE Policy & Regulatory Updates | Mar/Apr 2024 | [MNRE PDF](https://mnre.gov.in/static/uploads/2025/07/6808576f1d2db6d43962c7bd9e3f4e1c.pdf) | Official searchable restatement of S2 (outlay, components, age 18-45) |
| S4 | SCGJ-SAREP, *Skill Gap Assessment Across Green Hydrogen Sector in India* | March 2024 | [SCGJ PDF](https://sscgj.in/wp-content/uploads/2024/04/Skill-Gap-Assessment-GH2-sector-in-India.pdf) | Industry demand estimates to 2030; note on 10 MTPA vs 5 MTPA |
| S5 | Lok Sabha Starred Q 24, MNRE | 27 Nov 2024 | [sansad.in PDF](https://sansad.in/getFile/loksabhaquestions/annex/183/AS24_j7y4VC.pdf?source=pqals) | Confirms skilling guidelines issued 16 Mar 2024 |
| S6 | SECI CfP / amendment, citing SIA notification | 2024 | [SECI CfP](https://www.seci.co.in/uploads/tenders/CfP-DPR_for_Hydrogen_Hubs.pdf); [amendment](https://www.seci.co.in/Upload/Tender/SECI000180-4687103-Amendment-01-CfPforGreenHydogenHubs_final.pdf) | States NSDC was notified as SIA on 7 June 2024 (original OM not found) |
| S7 | PIB note, "Unlocking India's Green Hydrogen Production Potential" | 12 Nov 2025 | [PIB PDF](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251112690301.pdf) | "more than 5,600 trainees" **certified** |
| S8 | MSDE RPL SOP under NGHM, Draft v2.0 | 10 Nov 2025 | [CDN PDF](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2026/03/20260324162653259.pdf) | Draft; names NSDC as SIA; RPL age 18-50 |
| S9 | MNRE Annual Report 2025-26, ch. 5.5 | as on Dec 2025 (book 8 Jul 2026) | [CDN PDF](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2026/07/202607231039490269.pdf) | 43 QPs; 78 master trainers; 325 trainers aligned; **6,541 trainees certified** |
| S10 | NSDC/GeM evaluation ToR, bid GEM/2026/B/8122579, hosted by MNRE | bid dated 6 Oct 2026; progress "as on 31 Dec 2025" | [MNRE PDF](https://mnre.gov.in/static/uploads/2026/10/5b00a20eca8f9a686f8ff34c9fea62d9.pdf) | 6,954 certified under PMKVY 4.0 and industry-supported initiatives; 1,680 RPL sanctioned / 1,072 certified under NGHM RPL |
| S11 | Lok Sabha Unstarred Q 478, MNRE | 22 Jul 2026 | [sansad.in PDF](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU478_tpzCwV.pdf) | Funds utilised Rs. 46,39,604 (NGHM and PMKVY footnote); 8,149 **trained**, 7,248 **certified**, 14 States/UTs |
| S12 | Lok Sabha Unstarred Q 1258, MSDE | 27 Jul 2026 | [sansad.in PDF](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU1258_izrthE.pdf) | Maharashtra PMKVY: 58 + 189 **trained** on two GH job roles |
| S13 | PIB release PRID 2329321, and 2 Nov 2026 document | 28 Oct 2026 | [PIB page](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2329321&lang=1&reg=3); [PIB PDF](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/nov/doc_10351_20261102_17531001.pdf) | Repeats 8,149 trained and 7,248 certified across 14 States/UTs |
| S14 | NSDC NGHM programme page | fetched 28 Nov 2026 | [nsdcindia.org](https://www.nsdcindia.org/products/national-green-hydrogen-mission) | RPL pilot impact: 1200+ trained, 1100+ certified; 43 QPs; 403 trainers |
| S15 | SCGJ Annual Report FY 2024-25 | 2025 | [SCGJ PDF](https://sscgj.in/wp-content/uploads/2026/01/Annual-Report-Potrait-15.12.2025-Final-Soft.pdf) | 10 SCGJ GH qualifications; four SSCs named |
| S16 | SCGJ GH qualifications page | fetched 28 Nov 2026 | [sscgj.in](https://sscgj.in/green-hydrogen-2/) | Published SCGJ course / QP list |
| S17 | NQR file, Green Hydrogen Plant Technician, QG-04-ES-00146-2023-V1-SCGJ | NSQC 31 Jan 2023 | [nqr.gov.in PDF](https://www.nqr.gov.in/qualification/file/QF_Green%20Hydrogen%20Plant%20Technician.pdf_.pdf) | Official 6 lakh jobs citation; "up to 25000 technicians ... every year" as an expectation |
| S18 | NQR file, Junior Technician-Electrolyzer, QG-03-ES-00765-2023-V1-SCGJ | NSQC 31 Aug 2023 | [nqr.gov.in PDF](https://www.nqr.gov.in/qualification/file/QF_Green%20Hydrogen%20Plant%20Junior%20Technician-%20Electrolyser.pdf) | Verified NQR code and 330-hour duration |
| S19 | HSSC NGHM scheme page | fetched 28 Nov 2026 | [hsscindia.in](https://www.hsscindia.in/nghm-scheme.html) | "22" NCVET qualifications; PAC approval to train 1,010 RPL candidates |
| S20 | HSSC Green Hydrogen page | fetched 28 Nov 2026 | [hsscindia.in](https://www.hsscindia.in/green-hydrogen.html) | "17nos" NCVET qualifications (conflicts with S19); IIT Roorkee 1-4 Mar 2025 programme under PMKVY 4.0; one public-sector batch of 48 participants |
| S21 | India H2 Workforce Atlas (HyGOAT and Ekavikalp Pvt Ltd; HyGOAT-branded; open source) | dataset v1.5.0.1, Sep 2026 | [site](https://e740554.github.io/india-h2-jobs/); [repo](https://github.com/e740554/india-h2-jobs) | Supplementary occupational model; 5 MT / 2030 scenario exists; no official static headline job total quoted here |
| S22 | h2hubs.in | fetched 28 Nov 2026, HTTP 200 | [h2hubs.in](https://h2hubs.in/) | Site loads as a project-map front end; plant job counts were not extractable from static HTML, so no figure is taken from it |

Dropped or unused items are in the graveyard, not in this register.

---

## 3. Money versus targets versus people trained

### 3.1 What counts as a "target"

The 16 March 2024 guidelines (S2) sanction **Rs. 35 crore** to FY 2029-30. They do **not** set a number of people to be trained or certified. The only official people-scale number in the Mission itself (S1) is the 2030 outcome: "create over 6 lakh jobs." That is a job-creation estimate, not a scheme throughput target. Lok Sabha AU 478 (S11) is explicit: "There are no state wise targets under the capacity building and skill development programmes of the Ministry."

So the money test is: outlay versus reported utilisation, and rupees versus reported trained/certified people. The "targets" test in this section is limited to the **rupee outlay** and to the (absent) trainee target. The 6 lakh jobs figure is taken up in section 4 as a demand baseline, not as a training quota.

Scheme outlay split, read from page 6 of the official scanned guidelines (S2):

| Expense item (S2, Annex §4) | Budgeted expenditure |
| --- | ---: |
| STT and RPL based up-skilling | Rs. 28 crore |
| Enabling establishment of CoEs | Rs. 5 crore |
| Course, curricula and capacity building at ITI, Polytechnics, Schools and HEIs | Rs. 2 crore |
| **Total (FY 2023-24 to FY 2029-30)** | **Rs. 35 crore** |

The same page says this split "is tentative and fungible between different heads as per the directions of the Steering Committee."

### 3.2 Funds reported utilised

From Lok Sabha AU 478, Annexure-1, Table 1 (S11), column "Green hydrogen skilling*", footnote "*Fund under NGHM and PMKVY", amounts in rupees:

| Financial year | Funds utilised (Rs.) | Source label |
| --- | ---: | --- |
| 2021-22 | nil | S11, utilised |
| 2022-23 | nil | S11, utilised |
| 2023-24 | 1,20,076 | S11, utilised |
| 2024-25 | 1,19,528 | S11, utilised |
| 2025-26 | 44,00,000 | S11, utilised |
| **Total** | **46,39,604** | S11, utilised |

Arithmetic check: 1,20,076 + 1,19,528 + 44,00,000 = **46,39,604**. The published total is exact.

Against the scheme outlay of Rs. 35,00,00,000, reported utilisation of Rs. 46,39,604 is **1.33 percent**, with four years of the seven-year scheme window still to run after 2025-26. This percentage is a calculation from S2 and S11. It is **not** a government-published rate, and it must be read with the footnote: the column mixes NGHM and PMKVY. Allocations and releases, as distinct from utilisation, are not in the table. Mission-wide expenditure of ₹292.45 crore as on 6 August 2026 ([LS AU 4068](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU4068_WfzEW5.pdf)) is a different head and is not used here as a skilling figure.

### 3.3 People reported trained or certified

Each row keeps the source's own metric. Rows are not added together.

| As-on / period | Metric (source wording) | Number | Geography | Source |
| --- | --- | ---: | --- | --- |
| 12 Nov 2025 | "certification of more than 5,600 trainees in hydrogen-related qualifications" | more than 5,600 **certified** | not stated | S7 |
| Dec 2025 | "6,541 trainees have been certified" | 6,541 **certified** | not stated | S9 |
| 31 Dec 2025 | "6,954 candidates certified under PMKVY 4.0 and industry-supported initiatives" | 6,954 **certified** (PMKVY 4.0 + industry) | not stated | S10 |
| 31 Dec 2025 | "1,680 trainees sanctioned under RPL mode (FY 2025-26) and 1,072 certified under NGHM RPL scheme" | 1,680 **sanctioned**; 1,072 **certified** (NGHM RPL) | not stated | S10 |
| FY 2021-22 to 2025-26 | "trained and certified candidates ... under National Green Hydrogen Mission (NGHM)" | 8,149 **trained**; 7,248 **certified** | 14 States/UTs, sex-wise table | S11, repeated in S13 |
| Fetched 28 Nov 2026 | "RPL Pilot Impact: Individuals Trained: 1200+; Candidates Certified: 1100+" | 1200+ **trained**; 1100+ **certified** (RPL pilot) | not stated | S14 |
| PAC approval, undated on the page | "approved HSSC's proposal to train 1,010 industry candidates under [RPL]" | 1,010 **approved to train**, not certified | industry candidates | S19 |
| 10-12 June 2025 | one HSSC public-sector programme "Attended by 48 participants" | 48 **participants** | one public-sector site | S20 |
| MSDE annex, to 30.06.2026 | PMKVY, Maharashtra, Green Hydrogen Plant Entrepreneur / Technician | 58 and 189 **trained** | Maharashtra only | S12 |

Arithmetic check on S11 Table 3 (14 States/UTs): female trained 2,698 + male trained 5,451 = **8,149**; female certified 2,371 + male certified 4,877 = **7,248**. Each published total matches the sum of the published rows.

Certification rates implied by S11 (calculation, not a government rate): 7,248 / 8,149 = **88.9 percent** overall; female 2,371 / 2,698 = 87.9 percent; male 4,877 / 5,451 = 89.5 percent. Uttar Pradesh accounts for 2,831 of 8,149 trained (34.7 percent) and 2,468 of 7,248 certified (34.1 percent).

### 3.4 Reconciliation, and what does not reconcile

What holds:

- The Rs. 35 crore outlay is stable across S2, S3 and later citations.
- The 8,149 trained / 7,248 certified totals are internally consistent in S11 and are repeated in S13.
- Trainer counts align: S9's 78 master trainers and 325 trainers "aligned" add to 403, which is the "Trainers Certified: 403" figure on S14; S10 uses the same 78 and 325.

What does not yet add up, on the public record:

- **Certified counts at the end of 2025 are not one number.** S9 says 6,541 certified as on December 2025. S10, as on 31 December 2025, reports 6,954 certified under PMKVY 4.0 and industry-supported initiatives **and** 1,072 certified under NGHM RPL. Those two S10 lines add to 8,026, which is not the 6,541 in S9 and is also not the later 7,248 in S11. The documents do not explain the difference. They may be using different funding streams, different cut-off treatments, or different definitions of "certified." Until an official break-up exists, they are **not merged**.
- **Money and people sit on mixed funding streams.** S11's rupee column is footnoted "NGHM and PMKVY." S10 splits certificates between "PMKVY 4.0 and industry-supported initiatives" and "NGHM RPL." The Rs. 35 crore scheme cannot be divided by 8,149 or 7,248 to produce a meaningful cost per trainee.
- **There is still no official trainee target** against which 8,149 can be scored. The scheme window runs to FY 2029-30; 2025-26 utilisation of Rs. 44 lakh is the first year in S11 that is not just about Rs. 1.2 lakh.

---

## 4. Demand versus supply

### 4.1 Official job-creation baseline

S1 (Mission, January 2023) and later PIB and annual-report restatements: the 5 MMT per annum production target by 2030 is "likely to ... create over 6 lakh jobs." S9 describes this as "creation of over 6 lakh full time jobs." This is the official baseline. It is a 2030 job-creation outcome, not a 2026 training target.

### 4.2 Public industry-demand estimates (SCGJ-SAREP, March 2024)

S4 is a public Skill Council study, supported by the USAID SAREP programme, "to identify the skill gaps in the green hydrogen sector to fulfil the industry demand till 2030." Exact figures:

| Vertical | Published estimate by 2030 | Source wording |
| --- | ---: | --- |
| Renewable energy plant jobs for the 125 GW associated with NGHM | **3,15,913** | Table 7.3 total workforce requirement; "Approximately 3.15 lakh job opportunities" |
| Hydrogen production (all skill groups) | **2,83,817** | "A total of 2,83,817 are estimated across all skill groups," of which 88,749 in electrolyser installation, pipeline and commissioning and 64,474 in operations and maintenance |
| Electrolyser manufacturing | **11,316** | "A total of 11,316 jobs are estimated"; 6,675 in manufacturing, assembly and maintenance |
| Production + electrolyser manufacturing (study's own "overall ... across the verticals") | **2,95,133** | "The overall number of jobs created across the verticals is estimated to be 2,95,133." Check: 2,83,817 + 11,316 = 2,95,133 |

The study does not, in the paragraphs opened, print a single official total that adds the RE 3,15,913 to the 2,95,133. The arithmetic combination of the three published component totals is 3,15,913 + 2,95,133 = **6,11,046**. That combined total is a calculation from S4's components, not a heading the study itself prints.

Two caveats in S4 matter for the baseline:

- The study's capacity table builds to **10.00 MTPA** by 2030 (domestic plus an additional 5 MTPA "for green hydrogen export"). Footnote 61 says: "As per inputs from discussions, 6 lakh jobs estimated by MNRE are based on 10 MTPA green hydrogen production."
- The same section says a scenario "as per the NITI Aayog's target of 5 MTPA by 2030" "would be 50% of the projections from the National green hydrogen mission."

Those two sentences, if taken literally, would put the official "over 6 lakh jobs" alongside a 10 MTPA case, and would halve the study's projections under a 5 MTPA case. The Mission document itself (S1) attaches "over 6 lakh jobs" to the 5 MMT production target. This dossier records both statements and does **not** choose between them. That conflict is an audit lead, not a settled finding.

S4 also names five priority roles expected to face a significant skills gap: Green Hydrogen Plant Technician; Process Engineer; Electrolyser Technology Specialist (manufacturing and assembly); Operations & Maintenance Head / Manager; System Integration Specialist. Only some of these have a matching NCVET short-term qualification in the SCGJ list (S15, S16).

Plant-level job counts from announced projects were sought from [h2hubs.in](https://h2hubs.in/) (S22). The site loaded on 28 November 2026 but did not expose extractable job totals in static HTML, so no plant-by-plant demand figure is used.

### 4.3 The Atlas, as a disclosed supplementary input

The [India H2 Workforce Atlas](https://e740554.github.io/india-h2-jobs/) (S21) is the HyGOAT-branded open-source occupational model built by HyGOAT and Ekavikalp Pvt Ltd. The public repository (default branch `master`, updated 26 September 2026 UTC) includes a scenario explicitly labelled "NGHM 5 MT by 2030" (`nghm_5mt_2030`) and a mixed 5 MT scenario, plus PLFS 2023-24 Table 25 subdivision allocations for supply. The landing page is JavaScript-rendered; this pass does not quote a single headline job-total from it, because no static official total was published in the files opened, and inventing one from the model would break the source-link rule. What can be used now is the method: occupation profiles, a 5 MT / 2030 official-target scenario, and PLFS-based indicative supply, with the site's own caveat that the gap estimate is "indicative, not occupation-observed."

### 4.4 Supply against those baselines

Using S11/S13 as the latest official national trained/certified counts (and not merging earlier counts):

| Comparison | Demand or outcome (source) | Supply (S11/S13, FY 2021-22 to 2025-26) | Observation |
| --- | ---: | ---: | --- |
| Official 2030 job-creation outcome | over 6,00,000 jobs (S1, S9, S13) | 8,149 trained; 7,248 certified | Not comparable. The left column is a 2030 job outcome; the right column counts people trained or certified by 2026, not workers in jobs. No coverage percentage is computed. |
| S4 hydrogen production + electrolyser manufacturing | 2,95,133 (S4) | 8,149 trained; 7,248 certified | Same caution: different years and different units (jobs vs certificates). |
| S4 three-component arithmetic total | 6,11,046 (calculation from S4) | 8,149 trained; 7,248 certified | Same caution. |
| Official scheme trainee target | **not published** (S2, S11) | 8,149 trained; 7,248 certified | No official throughput target to score against. |

S2 says candidates are to be tracked for one year after training on Skill India Digital, and placement outcomes are in the scope of the S10 evaluation. No public placement number was found, so no placement ratio is reported.

---

## 5. Evidence chain

```mermaid
flowchart TD
  A["S1 Mission Jan 2023<br/>outlay Rs 19,744 cr<br/>over 6 lakh jobs by 2030<br/>skilling described, no trainee target"] --> B["S2 Guidelines 16 Mar 2024<br/>sanction Rs 35 cr to FY 2029-30<br/>split 28 + 5 + 2 cr, fungible<br/>no people-trained target"]
  B --> C["SIA: S2 says IA will be notified<br/>S6 SECI cites NSDC notified 7 Jun 2024<br/>original OM not found"]
  B --> D["S11 LS AU 478, 22 Jul 2026<br/>utilised Rs 46,39,604<br/>footnote NGHM and PMKVY"]
  B --> E["People certified or trained<br/>keep each source separate"]
  E --> E1["S7 Nov 2025: more than 5,600 certified"]
  E --> E2["S9 Dec 2025: 6,541 certified<br/>43 QPs, 78 + 325 trainers"]
  E --> E3["S10 as on 31 Dec 2025:<br/>6,954 PMKVY+industry certified<br/>1,072 NGHM RPL certified"]
  E --> E4["S11 and S13: 8,149 trained<br/>7,248 certified, 14 States/UTs"]
  A --> F["Demand baselines"]
  F --> F1["Official: over 6 lakh jobs at 5 MMT, 2030"]
  F --> F2["S4 SCGJ-SAREP Mar 2024:<br/>3,15,913 RE + 2,83,817 production<br/>+ 11,316 electrolyser mfg<br/>study also discusses 10 MTPA"]
  F --> F3["S21 Atlas, disclosed as HyGOAT and Ekavikalp Pvt Ltd<br/>5 MT 2030 scenario; no static total quoted"]
  D --> G["Money test: Rs 46.4 lakh utilised<br/>vs Rs 35 cr outlay = 1.33 percent<br/>mixed-funding footnote remains"]
  E4 --> H["Supply vs 6 lakh jobs is small<br/>and not a like-for-like test"]
  E2 --> I["Certified counts at end-2025<br/>do not share one official total"]
  E3 --> I
```

The money test and the official people counts are drawn in [charts/money-targets-demand.png](charts/money-targets-demand.png), with each count as a separate bar. The demand comparison is not charted, because a 2030 job outcome and a 2026 trainee stock are not like with like.

---

## 6. Graveyard: leads dropped or not used as figures

| Lead | Why it was dropped |
| --- | --- |
| A press report that "about 1.16 million" candidates would be trained by 2029-30 in connection with skill schemes | Not verified as an NGHM skilling-scheme target in S1, S2, or any parliamentary answer opened. Likely a different or broader scheme. **No figure used.** |
| Reading [LS AU 2987](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU2987_27NWXF.pdf)'s "MNRE grant is Rs. 35 crores" as the skilling outlay | The Rs. 35 crore in that answer is a grant for bunkering and refuelling facilities at V.O. Chidambaranar Port, not the skilling scheme. |
| Treating "43 Qualification Packs" as 43 SCGJ green-hydrogen job roles | S15 lists 10 SCGJ NCVET-approved GH qualifications. S19 and S20 give 22 and 17 HSSC qualifications, which already conflict with each other. No public list of all 43 was found. The official 43 count (S9, S10, S14) is kept as a count only, not as a verified list. |
| Combining S9's 6,541, S10's 6,954 and 1,072, and S11's 7,248 into one "true" certified total | The documents do not authorise a merge. Different dates, funding streams and labels. Kept as parallel official figures. |
| A cost-per-trainee from Rs. 35 crore or Rs. 46.39 lakh divided by 8,149 or 7,248 | Funding streams are mixed (S11 footnote; S10 split). **Calculation not used as a finding.** |
| Plant-wise job demand from h2hubs.in | Site loaded (S22) but job counts were not extractable. **No figure used.** |
| A single headline job total from the India H2 Workforce Atlas | The public landing page is JS-rendered; no static official total was quoted from the opened repo files. Using an unpublished or reconstructed total would break the source-link rule. |
| Secondary NQR codes not opened as NQR PDFs in this pass (for example QG-03-ES-00764 / 00766 / 00767, QG-04-ES-02027-2024) | Listed on some course pages; not independently opened here. Only S17 and S18 are treated as verified NQR files. |
| Age band 18-50 in the MSDE RPL SOP (S8) as if it replaced 18-45 in S2 | S8 is a draft. S2/S3 remain the sanctioned guidelines. The conflict is recorded as an open issue, not as a supersession. |

---


## 7. Open gaps

- No official people-trained target for the Rs. 35 crore scheme.
- No clean NGHM-only allocation / release / utilisation series (S11 mixes NGHM and PMKVY).
- Official certified counts at the end of 2025 do not share one published definition.
- No public placement series, despite a one-year tracking rule.
- No public list of the 43 QPs; SCGJ and HSSC published counts do not add, on their face, to a verified 43.
- The 7 June 2024 SIA notification is cited but not on the public file this pass could download.
- University and institute enrolments are not compiled; IIT Roorkee's March 2025 programme is documented without a headcount.
- Plant-level job counts from announced projects remain an open data task (h2hubs.in not extractable here).
- S4's note that MNRE's 6 lakh jobs estimate is based on 10 MTPA conflicts, on its face, with the Mission text that ties "over 6 lakh jobs" to the 5 MMT target. This is unresolved on the public record.

---

*Inventory: source-inventory.md. Charts: charts/money-targets-demand.png and charts/states.png. State table: states.csv. This dossier quotes only figures that have a source page in the register.*

---

## 8. Calculation check

The additions and percentages in sections 3 and 4 were re-run in a separate calculation pass, using only the published totals above (no company data, no new sources). Every published column total matched the sum of its published rows. Rs. 46,39,604 is 1.33 percent of Rs. 35 crore, but the AU 478 utilisation column mixes NGHM and PMKVY funds, so this is not an NGHM-only utilisation rate. NGHM-only utilisation is not published. The 6,541, 6,954, 1,072 and 7,248 certified figures were kept separate and not merged.


---

## 9. State reconciliation

This section covers seven States named for a harder pass: Rajasthan, Maharashtra, Gujarat, Tamil Nadu, Andhra Pradesh, Telangana and Odisha. The window remains January 2023 to the date of this work. Every figure below has a source page. Figures without a source link were dropped. Public bodies are named; private training providers are not. Official SIGHT awardees are named as they appear in the parliamentary annex. A 2026 stock of people trained or certified is not a 2030 jobs or capacity outcome.

The additions, uniquely located SIGHT totals and people-per-1,000-TPA ratios were re-run in a separate calculation pass. `tests/test_nghm_skilling_data.py` re-checks them against [states.csv](states.csv) on every test run.

Companion files: [states.csv](states.csv) and [charts/states.png](charts/states.png).

### 9.1 What the sources do and do not break down by State

The only official national table that breaks NGHM trained and certified counts by State is Table 3 of [Lok Sabha Unstarred Question 478](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU478_tpzCwV.pdf) (MNRE, answered 22 July 2026), covering FY 2021-22 to 2025-26. It reports 8,149 trained and 7,248 certified in 14 States/UTs. The six of those 14 that are in this pass sum to 2,923 trained and 2,555 certified, which is 35.87% and 35.25% of the national totals. Telangana is not among the 14.

These official sources publish national certified or trained totals but **no State table** for NGHM skilling, so they cannot be reconciled State by State and are not merged with Table 3:

- [MNRE Annual Report 2025-26](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2026/07/202607231039490269.pdf): 6,541 certified as on December 2025.
- [Concurrent evaluation terms of reference](https://mnre.gov.in/static/uploads/2026/10/5b00a20eca8f9a686f8ff34c9fea62d9.pdf): 6,954 certified under PMKVY 4.0 and industry-supported initiatives, and 1,072 certified under NGHM RPL, as on 31 December 2025. State Action Plans received from Maharashtra, Bihar, Kerala, Andhra Pradesh, Karnataka and Rajasthan. The sample is to cover all 14 participating States/UTs, "prioritizing sampling in active green hydrogen hubs/pilot states (e.g., Gujarat, Rajasthan, Andhra Pradesh, Karnataka, Odisha, Tamil Nadu)."
- [PIB 12 November 2025](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251112690301.pdf): more than 5,600 certified.
- [PIB 28 October 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2329321&lang=1&reg=3) and the [2 November 2026 PIB document](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/nov/doc_10351_20261102_17531001.pdf): repeat 8,149 trained and 7,248 certified across 14 States/UTs.

No public SCGJ, NSDC or Skill India dashboard was found that publishes an NGHM trained or certified count for these seven States. The two other official people counts that do appear are kept under their own definitions and are **not** added to Table 3.

Announced production and manufacturing capacity is taken from [Lok Sabha Unstarred Question 2849](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU2849_PMEfUA.pdf) (MNRE, answered 5 August 2026). As of July 2026, no supported SIGHT electrolyser or green hydrogen production facility was fully commissioned and no incentives had been disbursed. AU 2849 states no official project-level job counts. Mode 1 totals below count only awards whose project location is uniquely in that State. The HHP Two Pvt Ltd award of 10,000 TPA lists four locations in one row: Gopalpur, Odisha; MMRDA Region, Maharashtra; Tirupati District, Andhra Pradesh; and Hyderabad, Telangana, and is **not** split.

[h2hubs.in](https://h2hubs.in/) loaded earlier in this pass as an HTTP 200 landing page (about 7 KB of static HTML, with a "Tour to Hydrogen hubs in India" video). Common project-data paths returned 404. Plant and job counts could not be extracted. A later fetch failed on a TLS certificate check. No h2hubs figure is used.

### 9.2 Seven-State table (AU 478 Table 3 and uniquely located SIGHT Mode 1)

| State | Trained | Certified | Female trained / certified | Male trained / certified | Uniquely located Mode 1 (TPA) | Trained per 1,000 TPA | Certified per 1,000 TPA | Electrolyser uniquely located (MWPA) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rajasthan | 653 | 582 | 141 / 116 | 512 / 466 | 0 | n/a | n/a | 0 |
| Maharashtra | 613 | 539 | 143 / 123 | 470 / 416 | 0 | n/a | n/a | 101.5 |
| Gujarat | 725 | 643 | 158 / 149 | 567 / 494 | 239,000 | 3.0335 | 2.6904 | 2,110 |
| Tamil Nadu | 217 | 193 | 7 / 7 | 210 / 186 | 180,000 | 1.2056 | 1.0722 | 0 |
| Andhra Pradesh | 331 | 320 | 96 / 94 | 235 / 226 | 90,000 | 3.6778 | 3.5556 | 300 |
| Telangana | not in Table 3 | not in Table 3 | not in Table 3 | not in Table 3 | 0 | n/a | n/a | 0 |
| Odisha | 384 | 278 | 82 / 51 | 302 / 227 | 190,500 | 2.0157 | 1.4593 | 0 |
| **Six Table 3 States** | **2,923** | **2,555** |  |  | **699,500** |  |  | **2,511.5** |

Ratios are people in the AU 478 stock per 1,000 TPA of uniquely located Mode 1 awards. They are left blank where that denominator is zero. Mode 2 awards and the unsplittable HHP Two 10,000 TPA are not in the denominator.

Mode 1 addends (AU 2849):

- Gujarat: UPL Limited 10,000 (Jhagadia, Bharuch) + Reliance Green Hydrogen and Green Chemicals Limited 90,000 (Moti Khavdi, Jamnagar) + L&T Energy Green Tech Limited 90,000 (Gujarat) + Reliance Green Hydrogen and Green Chemicals Limited 49,000 (Dahej, Bharuch) = 239,000 TPA.
- Odisha: CESC Projects Limited 10,500 (Gopalpur/Paradeep) + ACME Cleantech Solutions Pvt Ltd 90,000 (Gopalpur Industrial Park, Ganjam) + Waaree Clean Energy Solutions Private Limited 90,000 (Gopalpur, Ganjam) = 190,500 TPA.
- Tamil Nadu: Green Infra Renewable Energy Farms Private Limited 90,000 + AM Green Ammonia (India) Private Limited 90,000, both Tuticorin (Thoothukudi) = 180,000 TPA.
- Andhra Pradesh: Greenko ZeroC Pvt Ltd 90,000 (Kakinada) only. The Ocior Energy Mode 2B award of 5,000 TPA at Visakhapatnam Refinery is recorded separately and is not in this total.
- Maharashtra, Telangana and Rajasthan: no uniquely located Mode 1 award.

Electrolyser addends (AU 2849): Gujarat Tranche I 300 + 100 + 300 + 63 + 198.5 = 961.5 MWPA; Tranche II 101.5 + 200 + 237 + 300 (under finalization, Gujarat) + 10 + 300 = 1,148.5 MWPA; total 2,110 MWPA (Avaada 49.5 MWPA excluded because land identification was under progress and no State was named). Andhra Pradesh 300 MWPA (Kakinada). Maharashtra 101.5 MWPA (Mohadi, Jalgaon). The other four States in this set: 0 in the annexes.

### 9.3 Per-State findings

**Rajasthan.** AU 478: 653 trained, 582 certified. The [Rajasthan Green Hydrogen Policy, 2023](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2023/10/202310111124003507.pdf) (Energy Department notification No. F 20(17)Energy/2021 dated 29 September 2023) sets a target of 2,000 kTPA of green hydrogen by 2030, at least one green hydrogen valley, at least one electrolyser gigafactory, at least 20 per cent of India's green hydrogen exports, and up to 10 per cent blending in natural-gas pipelines for gas produced in the State by 2030. Clauses 7 and 8 promote equipment manufacturing for job creation and R&D centres with testing, skilling and incubation facilities. There is no numerical trainee or jobs target. AU 2849 lists no uniquely located Mode 1 production award and no electrolyser award in Rajasthan. [PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/nov/doc_10351_20261102_17531001.pdf) records that the Jodhpur Hydrogen Valley Innovation Cluster has been awarded. A State Action Plan is listed as received in the evaluation ToR.

**Maharashtra.** AU 478: 613 trained, 539 certified. Separately, [Lok Sabha Unstarred Question 1258](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU1258_izrthE.pdf) (MSDE, answered 27 July 2026) reports Maharashtra PMKVY trained counts of 58 (Green Hydrogen Plant Entrepreneur) and 189 (Green Hydrogen Plant Technician), or 247 in those two roles. That slice is not added to 613/539. The official [Maharashtra Harit Hydrogen Policy 2023](https://www.mahaurja.maharashtra.gov.in/Site/Upload/pdf/GHPolicy2023.pdf) (in force to 31 March 2030 or a new policy) targets 500 kTPA of production capacity by 2030, with incentives limited until 500 kTPA or 5 GW of operational electrolyser capacity, whichever is reached first. Objective 4.8 is to build a skilled workforce and employment. The GR sets aside about Rs 4.00 crore a year, Rs 40.00 crore over 10 years, for skilled manpower for a dedicated GH2 cell, workshops, skill development, ease of doing business and a single window. There is no numerical trainee target. There is no uniquely located Mode 1 award (only the unsplittable HHP Two 10,000 TPA, which names MMRDA Region among four locations). Component I includes 101.5 MWPA of electrolyser capacity at Mohadi, Jalgaon. Mode 2A includes a project location at Dhule; NTPC Renewable Energy Limited is exploring a location in Maharashtra and Madhya Pradesh (not fixed). The Pune HVIC has been awarded. A State Action Plan is listed as received. A later fetch of the official policy URL failed on TLS; the figures are from the official PDF previously downloaded from that URL.

**Gujarat.** AU 478: 725 trained, 643 certified, the highest Table 3 counts in this set, against the largest uniquely located Mode 1 total (239,000 TPA) and 2,110 MWPA of uniquely located electrolyser awards. The [Gujarat Green Hydrogen Policy-2025](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2026/01/20260105606580019.pdf), as summarised in MNRE's Policy & Regulatory Updates, December 2025 edition (file dated January 2026), targets 3 MMTPA of production capacity by 2035, about 30 GW of electrolyser capacity and 75 GW of renewable capacity, about INR 5,00,000 crore of investment, and "around 6,00,000 direct and indirect green jobs." That jobs figure is a 2035 policy objective and is not used as the 2026 ratio denominator. Deendayal Port (Kandla) is a recognised hub; an indigenous 1 MW plant was commissioned at Kandla Port in July 2025. No State Action Plan from Gujarat is listed as received in the ToR sentence. The department PDF itself was not independently extracted this pass; the figures used are those in the MNRE compilation.

**Tamil Nadu.** AU 478: 217 trained, 193 certified, of which only 7 trained and 7 certified are female. Uniquely located Mode 1 awards at Tuticorin total 180,000 TPA, the third-largest in this set, and the lowest people-per-1,000-TPA ratios (1.2056 trained, 1.0722 certified). There is no uniquely located electrolyser award. V.O. Chidambaranar Port (Tuticorin) is a recognised hub. The [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2329321&lang=1&reg=3) list of six States with dedicated green hydrogen policies does not include Tamil Nadu, and Tamil Nadu is not among the States named there as having integrated hydrogen into existing frameworks. No official State production or jobs target was located in a State policy PDF this pass. No State Action Plan is listed as received in the ToR.

**Andhra Pradesh.** AU 478: 331 trained, 320 certified. Table 2 of the same reply, which exists only because the question asked for this State, shows Green hydrogen skilling funds utilised of Rs 5,93,860 in FY 2025-26 and nil in the earlier years shown. That line is footnoted nationally as funds under NGHM and PMKVY, so it is not a clean mission-only figure. Uniquely located Mode 1 capacity is 90,000 TPA at Kakinada, plus 300 MWPA of electrolyser capacity, plus a separate Mode 2B award of 5,000 TPA at Visakhapatnam Refinery. The Andhra Pradesh Green Hydrogen and Green Ammonia Policy, 2023 (G.O.Ms.No.14 dated 20 June 2023), ([official G.O.](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2023/10/202310111630102631.pdf)), states a target of 0.5 MTPA of green hydrogen or 2.0 MTPA of green ammonia in five years, and 12,000 jobs per MTPA of green hydrogen production. Skill measures include courses in existing skill centres, a digital manpower platform and apprenticeships. If the 0.5 MTPA production target were met, the policy factor would imply 6,000 jobs (0.5 x 12,000). That is a planning factor, not a stated job count on a SIGHT award. A State Action Plan is listed as received. **These 2023 policy figures are historical.** The [Andhra Pradesh Integrated Clean Energy Policy, 2024](https://nredcap.in/PDFs/2024/2024ENY_33768_MS37.pdf) (G.O.Ms.No.37 dated 30 October 2024) lists the 2023 Green Hydrogen and Green Ammonia Policy among the policies that "shall cease to exist" (clause 3.1(g)), and sets a green hydrogen target of 1.50 MTPA. The 6,000 implied jobs above apply only to the superseded 2023 target.

**Telangana.** Telangana is absent from AU 478 Table 3. Other annexes of the same reply give Telangana counts of 575 trained and certified under Suryamitra / Jal-urjamitra / Vayumitra and 6,753 trained under PMSGMBY; those programmes are not NGHM skilling and are not used as GH2 trainee counts. The [Telangana Clean and Green Energy Policy 2025](https://tgredco.telangana.gov.in/Updates_2025/Telangana_Clean_and_Green_Energy_Policy_2025.pdf) (G.O.Ms.No.2 dated 11 January 2025) is the operative instrument. [Invest Telangana](https://invest.telangana.gov.in/sectors/energy-and-cleantech/) states official targets of 418 KTPA of green hydrogen by FY30 and 554 KTPA by FY35. PIB classifies Telangana as integrating hydrogen into existing frameworks, not as one of the six States with a dedicated GH policy. There is no uniquely located Mode 1 award (only the unsplittable HHP Two 10,000 TPA, which names Hyderabad among four locations), no uniquely located electrolyser award, and none of the three recognised port hubs or four awarded HVICs is in Telangana. No State Action Plan is listed as received. The official policy PDF is an 83-page scan; skill clauses were not independently quoted from the PDF this pass.

**Odisha.** AU 478: 384 trained, 278 certified, against 190,500 TPA of uniquely located Mode 1 awards. PIB lists Odisha among States that have integrated hydrogen into existing frameworks. The working notes cite the Odisha Industrial Policy Resolution 2022, but no public URL for that document was recorded, so its clauses and incentive figures are not reproduced here. Odisha Renewable Energy Policy 2022 was not independently downloaded this pass. Mode 2A includes two project locations in Odisha (Kendarapada and Gopalpur); offtake capacities are not added to Mode 1 TPA. Paradip Port is a recognised hub, and an Odisha HVIC has been awarded. The SCGJ Annual Report records a 14 August 2024 MoU with Odisha DSDE/OSDA for Solar PV and Green Hydrogen NSQF roles under NUA Odisha, and a value-chain workshop in Bhubaneswar, but no official GH trainee headcount. No State Action Plan is listed as received.

### 9.4 Top three red flags

1. **Telangana has an official 418 KTPA target by FY30 and is a named location in the HHP Two 10,000 TPA award, but it has no published NGHM trained or certified count.** It is not in AU 478 Table 3. The only official people counts for the State in that reply belong to other programmes and were not used.
2. **Tamil Nadu has 180,000 TPA of uniquely located Mode 1 awards at Tuticorin, plus a recognised port hub, but only 217 trained and 193 certified in AU 478**, the lowest people-per-1,000-TPA ratios in this set (1.2056 and 1.0722). Only 7 of those trainees are recorded as female. The State has no dedicated GH policy in the official PIB list and no State Action Plan listed as received.
3. **Rajasthan has an official 2,000 kTPA production target by 2030, a Jodhpur HVIC, a received State Action Plan, and 653 trained / 582 certified, but AU 2849 lists no uniquely located Mode 1 production award and no electrolyser award in the State.** This is the inverse pattern: official trainees and an ambitious policy target, without a uniquely located SIGHT production award on the public annex.

Gujarat and Odisha show a related, milder form of flag 2: large uniquely located Mode 1 awards (239,000 TPA and 190,500 TPA) against mid-hundreds of official trainees. Those stocks are still 2026 counts, not 2030 outcomes, and as of July 2026 the SIGHT plants had not been commissioned.

### 9.5 Gaps

- No State split of the 6,541, 6,954, 1,072 or "more than 5,600" certified series.
- No official project-level job counts in AU 2849, and no extractable plant job counts from h2hubs.in.
- No official people-trained target for the Rs 35 crore national skilling scheme, and no numerical trainee target in the seven State policies as extracted.
- HHP Two 10,000 TPA cannot be allocated by State from the published annex.
- SIGHT awards in these States were not commissioned as of July 2026.
- A later fetch of the Maharashtra policy URL failed TLS; Gujarat's department PDF was not independently extracted (MNRE compilation used instead); the Telangana policy PDF is an unquoted scan; Odisha Renewable Energy Policy 2022 was not downloaded; no public URL was recorded for Odisha IPR 2022, so its clauses are not used.
- State-wise NGHM skilling funds are published only for Andhra Pradesh (Rs 5,93,860 in FY 2025-26, mixed NGHM and PMKVY footnote).
- No public placement series by State.
- Maharashtra's Rs 40 crore State skill budget has no published utilisation figure in the extracts.

