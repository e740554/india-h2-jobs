# NGHM skilling audit: method and limitations

**Disclosure.** The India H2 Workforce Atlas is a HyGOAT-branded open-source project built by HyGOAT and Ekavikalp Pvt Ltd. This audit is a public-source watchdog and method demo. It is not a government forecast and not a substitute for the Atlas demand or supply model.

This note states how the audit in this folder was built and where its numbers stop. The published summary is the "NGHM skilling audit: method and limits" section of the Atlas methodology page (`/methodology/#nghm-skilling-audit`). The State table is published at `/nghm-skilling/`.

## Method

1. **Collect.** Take figures only from official public documents: Lok Sabha answers, MNRE and MSDE documents, PIB releases, NSDC and Sector Skill Council pages, and State policy documents. [source-inventory.md](source-inventory.md) lists each source with its URL and the quoted facts.
2. **Link.** Keep every figure linked to its source page. Drop any figure without a source link. [dossier.md](dossier.md) section 6 (graveyard) records leads that were dropped and why.
3. **Check.** Re-run every published addition, share and ratio from the published totals. `tests/test_nghm_skilling_data.py` re-checks the State table in [states.csv](states.csv) on every test run.
4. **Keep definitions apart.** Each official count keeps the source's own words (trained, certified, sanctioned, approved to train). Counts from different sources are listed side by side, not merged.
5. **Name public bodies only.** Public bodies are named. Official SIGHT awardees are named as they appear in Lok Sabha AU 2849. Private training providers are not named.

The approach follows the [One Road Two Bills](https://aiwatchdogs.in/projects/one-road-two-bills) pattern: gather leads from official documents, run a fixed arithmetic check, and retire unsourced claims.

## Limitations

- **A 2026 trainee stock is not a 2030 jobs or capacity outcome.** [Lok Sabha AU 478](https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU478_tpzCwV.pdf) reports 8,149 trained and 7,248 certified for FY 2021-22 to 2025-26. The [Mission document](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2023/01/2023012338.pdf) gives "over 6 lakh jobs" as a 2030 outcome of the production target. Comparing the two is a comparison of different years and different units. As of July 2026, Lok Sabha AU 2849 reports that no supported SIGHT electrolyser or production facility was fully commissioned.
- **Uniquely located SIGHT Mode 1 TPA excludes the HHP Two 10,000 TPA award.** The HHP Two Pvt Ltd award lists four locations in one row (Gopalpur, Odisha; MMRDA Region, Maharashtra; Tirupati District, Andhra Pradesh; Hyderabad, Telangana). The annex does not split it by State, so the audit does not allocate it. Mode 2 awards are also outside the Mode 1 denominator. The AU 2849 link is the [Lok Sabha questions search page](https://sansad.in/ls/questions), because a direct annex URL was not recorded.
- **Official certified series do not share one definition.** The [MNRE Annual Report 2025-26](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2026/07/202607231039490269.pdf) gives 6,541 certified as on December 2025. The [evaluation terms of reference](https://mnre.gov.in/static/uploads/2026/10/5b00a20eca8f9a686f8ff34c9fea62d9.pdf) give 6,954 certified under PMKVY 4.0 and industry-supported initiatives and 1,072 certified under NGHM RPL, as on 31 December 2025. [PIB, 12 November 2025](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251112690301.pdf) gives more than 5,600 certified. AU 478 gives 7,248 certified. None of these except AU 478 has a State split. The audit does not merge them into one total.
- **There is no official people-trained target for the Rs 35 crore scheme.** The [16 March 2024 guidelines](https://cdnbbsr.s3waas.gov.in/s3716e1b8c6cd17b771da77391355749f3/uploads/2024/03/202403161721417787.pdf) sanction Rs 35 crore to FY 2029-30 but set no number of people to train or certify. AU 478 states that there are no State-wise targets under the Ministry's capacity-building and skill-development programmes.
- **Money and people sit on mixed funding streams.** The AU 478 utilisation column is footnoted "Fund under NGHM and PMKVY". The audit therefore does not compute a cost per trainee.
- **Atlas outputs are not official counts.** Atlas occupation scores and modeled demand are not official trainee or placement counts. The audit does not use them as such, and it quotes no headline job total from the Atlas.
- **No placement data.** The guidelines require one-year tracking of trainees on Skill India Digital, but no public placement series was found.

## What the audit does not do

- It does not forecast demand or supply.
- It does not score training quality or course relevance.
- It does not include draft RTI questions. None has been filed.
