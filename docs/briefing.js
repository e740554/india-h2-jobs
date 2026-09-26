// Print briefing renderer. The Atlas runtime owns the data and print lifecycle.
(function (global) {
  "use strict";

  function render(sheet, model) {
    if (!sheet || !model) return;
    const doc = sheet.ownerDocument;
    sheet.textContent = "";
    sheet.classList.add("atlas-report");

    function node(tag, className, value) {
      const element = doc.createElement(tag);
      if (className) element.className = className;
      if (value != null) element.textContent = String(value);
      return element;
    }

    function append(parent, tag, className, value) {
      const element = node(tag, className, value);
      parent.appendChild(element);
      return element;
    }

    function count(value) {
      const number = finiteNumber(value);
      return number == null ? "Not available" : number.toLocaleString("en-IN");
    }

    function finiteNumber(value) {
      if (value == null || value === "") return null;
      const number = Number(value);
      return Number.isFinite(number) ? number : null;
    }

    function score(value) {
      const number = Number(value);
      return value == null || !Number.isFinite(number) ? "Unscored" : number.toFixed(1) + " / 10";
    }

    function decoded(value) {
      return String(value == null ? "" : value).replace(/&(?:amp|lt|gt|quot|apos|#(?:x[0-9a-f]+|[0-9]+));/gi, function (entity) {
        const named = { "&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"', "&apos;": "'" };
        const key = entity.toLowerCase();
        if (named[key]) return named[key];
        const hex = key.startsWith("&#x");
        const code = parseInt(key.slice(hex ? 3 : 2, -1), hex ? 16 : 10);
        return Number.isFinite(code) && code > 0 && code <= 0x10ffff ? String.fromCodePoint(code) : entity;
      });
    }

    function section(title, kicker) {
      const wrapper = append(sheet, "section", "report-section");
      const heading = append(wrapper, "div", "report-section-heading");
      append(heading, "span", "report-section-kicker", kicker);
      append(heading, "h2", "report-h2", title);
      return wrapper;
    }

    function table(parent, headings, rows, className) {
      const element = append(parent, "table", "report-table " + (className || ""));
      const thead = append(element, "thead");
      const header = append(thead, "tr");
      headings.forEach(function (label) { append(header, "th", "", label); });
      const body = append(element, "tbody");
      rows.forEach(function (cells) {
        const tr = append(body, "tr");
        cells.forEach(function (cell) { append(tr, "td", "", cell); });
      });
      return element;
    }

    const mode = model.mode === "scenario" || model.mode === "gap" ? model.mode : "atlas";
    const isScenario = mode !== "atlas";
    const modeLabel = mode === "gap" ? "Supply and demand" : mode === "scenario" ? "Scenario" : "Atlas";

    const masthead = append(sheet, "header", "report-masthead");
    const mastheadTop = append(masthead, "div", "report-masthead-top");
    const brand = append(mastheadTop, "div", "report-brand");
    append(brand, "span", "report-brand-hy", "Hy");
    append(brand, "span", "report-brand-goat", "GOAT");
    append(mastheadTop, "span", "report-edition", "INDIA H₂ WORKFORCE ATLAS");
    append(masthead, "p", "report-eyebrow", "RESEARCH BRIEFING / " + modeLabel.toUpperCase());
    append(masthead, "h1", "report-title", "Workforce Briefing");
    append(masthead, "p", "report-deck", isScenario
      ? "Modeled workforce demand within the selected geography and year."
      : "Roles and skills connected to India's hydrogen economy.");

    const meta = append(masthead, "dl", "report-meta");
    const metadata = [["View", modeLabel], ["Geography", model.regionLabel || "All India (National)"]];
    if (isScenario && model.scenarioLabel) {
      metadata.push([model.targetCustomized ? "Scenario preset (target customized)" : "Scenario preset", model.scenarioLabel]);
    }
    if (isScenario && model.targetMt != null && Number.isFinite(Number(model.targetMt))) {
      metadata.push(["H₂ target", Number(model.targetMt).toFixed(1) + " MT"]);
    }
    if (isScenario && model.year != null && model.year !== "") metadata.push(["Year", model.year]);
    metadata.forEach(function (entry) {
      const item = append(meta, "div", "report-meta-item");
      append(item, "dt", "", entry[0]);
      append(item, "dd", "", entry[1]);
    });
    const version = model.datasetVersion ? "Dataset v" + model.datasetVersion : "Dataset version unavailable";
    const updated = model.datasetUpdatedLabel ? " · Updated " + model.datasetUpdatedLabel : "";
    append(masthead, "p", "report-provenance", version + updated + " · Indicative research estimates");
    const scope = append(masthead, "div", "report-scope");
    append(scope, "span", "report-scope-label", "Scope");
    append(scope, "p", "report-scope-value", model.scopeLabel || "Scope details unavailable");

    const phaseTotals = Array.isArray(model.phaseTotals) ? model.phaseTotals : [];
    const modeledDemand = phaseTotals.reduce(function (sum, item) {
      return sum + (Number(item.headcount) || 0);
    }, 0);
    const numbers = append(sheet, "section", "report-numbers");
    append(numbers, "h2", "report-sr-only", "Key numbers");
    const figures = [
      ["Occupations in scope", count(model.scopeCount)],
      ["Sectors covered", count(model.sectorCount)],
      ["H₂-ready occupations", count(model.h2ReadyCount)],
    ];
    if (isScenario) figures.push(["Modeled workers", count(modeledDemand)]);
    figures.forEach(function (entry) {
      const figure = append(numbers, "div", "report-number");
      append(figure, "strong", "report-number-value", entry[1]);
      append(figure, "span", "report-number-label", entry[0]);
    });
    append(sheet, "p", "report-context", "Occupation counts describe profiles in scope. They are not counts of employed workers.");

    if (isScenario) {
      const workforce = section("Workforce demand", "01 / MODEL");
      append(workforce, "p", "report-section-intro",
        "Demand is modeled from scenario coefficients and allocated to occupations. It does not measure hiring or vacancies.");
      const demandRows = (Array.isArray(model.demandRows) ? model.demandRows : [])
        .slice().sort(function (a, b) { return Number(b.demand || 0) - Number(a.demand || 0); });
      const shownDemand = demandRows.slice(0, 15);
      if (shownDemand.length) {
        append(workforce, "h3", "report-h3", "Top occupations by modeled demand");
        table(workforce, ["Occupation", "NCO", "Modeled workers", "Dominant phase"], shownDemand.map(function (row) {
          return [decoded(row.title), row.nco_code || "-", count(row.demand), row.phase_dominant || "-"];
        }), "report-demand-table");
        const omitted = Math.max(0, Number(model.demandOmittedCount) || 0) + Math.max(0, demandRows.length - 15);
        append(workforce, "p", "report-table-note", "Top " + shownDemand.length + " shown; " +
          omitted.toLocaleString("en-IN") + " additional occupations are not shown.");
      } else {
        append(workforce, "p", "report-empty", "No modeled occupation demand is allocated in this view.");
      }

      if (modeledDemand > 0 && phaseTotals.length) {
        const phases = append(workforce, "div", "report-phases");
        append(phases, "h3", "report-h3", "Lifecycle phase totals");
        phaseTotals.forEach(function (entry) {
          const value = Math.max(0, Number(entry.headcount) || 0);
          const line = append(phases, "div", "report-phase");
          append(line, "span", "report-phase-name", entry.phase || "-");
          const track = append(line, "span", "report-phase-track");
          const fill = append(track, "span", "report-phase-fill");
          fill.style.width = (100 * value / modeledDemand).toFixed(2) + "%";
          append(line, "strong", "report-phase-value", count(value));
        });
      }
      append(workforce, "p", "report-caveat", "Allocation is indicative. Geography totals cover mapped hydrogen clusters, not statewide employment.");
    }

    if (!isScenario) {
      const roles = section("Explore roles", "01 / OCCUPATIONS");
      append(roles, "p", "report-section-intro",
        "Ranked by H₂ adjacency score. A score is a research indicator, not a worker estimate.");
      const occupationRows = (Array.isArray(model.occupationRows) ? model.occupationRows : [])
        .slice().sort(function (a, b) {
          const left = a.h2_adjacency;
          const right = b.h2_adjacency;
          if (left == null) return right == null ? 0 : 1;
          if (right == null) return -1;
          return Number(right) - Number(left);
        });
      const shownRoles = occupationRows.slice(0, 15);
      if (shownRoles.length) {
        table(roles, ["Occupation", "NCO", "Sector", "H₂ adjacency"], shownRoles.map(function (row) {
          return [decoded(row.title), row.nco_code || "-", decoded(row.sector || "-"), score(row.h2_adjacency)];
        }), "report-roles-table");
        const scopeCount = Number(model.scopeCount);
        const omitted = Math.max(0, occupationRows.length - 15, Number.isFinite(scopeCount) ? scopeCount - shownRoles.length : 0);
        append(roles, "p", "report-table-note", "Top " + shownRoles.length + " shown; " +
          omitted.toLocaleString("en-IN") + " additional profiles are not shown.");
      } else {
        append(roles, "p", "report-empty", "No occupation profiles are available in this scope.");
      }
    }

    if (mode === "gap") {
      const gap = section("Supply and demand", "02 / GAP");
      gap.classList.add("report-section-compact");
      const summary = model.gapSummary || {};
      const covered = finiteNumber(summary.covered_count);
      const uncovered = finiteNumber(summary.uncovered_count);
      const net = finiteNumber(summary.gap_total);
      const hasCoverage = covered != null && covered > 0;
      const comparable = hasCoverage && finiteNumber(summary.supply_total) != null &&
        finiteNumber(summary.demand_total) != null;
      const netLabel = !comparable || net == null ? "Net comparison unavailable"
        : net > 0 ? "Estimated surplus" : net < 0 ? "Estimated shortage" : "Balanced";
      const netValue = !comparable || net == null ? "Not available" : count(Math.abs(net));
      const gapFigures = append(gap, "dl", "report-gap-numbers");
      [["Estimated supply (covered occupations)", count(comparable ? summary.supply_total : null)],
        ["Modeled demand (covered occupations)", count(comparable ? summary.demand_total : null)],
        [netLabel, netValue],
        ["Shortage occupations", count(comparable ? summary.shortage_count : null)],
        ["Total estimated shortage", count(comparable ? summary.shortage_total : null)]].forEach(function (entry) {
        const item = append(gapFigures, "div", "report-gap-number");
        append(item, "dt", "", entry[0]);
        append(item, "dd", "", entry[1]);
      });
      if (covered != null && uncovered != null) {
        append(gap, "p", "report-coverage", count(covered) + " of " + count(covered + uncovered) +
          " occupations have supply estimates.");
      } else {
        append(gap, "p", "report-coverage", "Supply coverage is unavailable.");
      }
      if (covered === 0) {
        append(gap, "p", "report-caveat", "No covered occupations are available for a supply and demand comparison.");
      } else if (hasCoverage && !comparable) {
        append(gap, "p", "report-caveat", "Supply or demand totals are unavailable for a comparison.");
      }
      if (uncovered != null && uncovered > 0) {
        const uncoveredDemand = finiteNumber(summary.uncovered_demand);
        append(gap, "p", "report-caveat", count(uncovered) + " occupations have no supply estimate. " +
          (uncoveredDemand == null ? "Their modeled demand is unavailable."
            : "Their modeled demand of " + count(uncoveredDemand) + " workers is excluded from this comparison."));
      }
      append(gap, "p", "report-caveat", summary.caveat ||
        "Supply estimates are indicative subdivision allocations, not observed occupation counts.");
    }

    const pathways = Array.isArray(model.pathwayHighlights) ? model.pathwayHighlights.slice(0, 5) : [];
    if (pathways.length) {
      const pathwaySection = section("Reskilling pathways", mode === "gap" ? "03 / PATHWAYS" : "02 / PATHWAYS");
      pathwaySection.classList.add("report-section-compact");
      append(pathwaySection, "p", "report-section-intro", "Illustrative links between source and target occupations.");
      table(pathwaySection, ["From", "To", "Months", "Skill overlap"], pathways.map(function (item) {
        const overlap = Number(item.overlap);
        return [decoded(item.source_title), decoded(item.target_title), count(item.months),
          Number.isFinite(overlap) ? Math.round(overlap * 100) + "%" : "-"];
      }), "report-pathways-table");
    }

    const notes = append(sheet, "footer", "report-notes");
    append(notes, "h2", "report-h2", "How to read this briefing");
    append(notes, "p", "report-limitation",
      mode === "gap"
        ? "These are indicative workforce estimates, not measured vacancies or individual readiness. Demand comes from scenario allocations. PLFS supply uses subdivision estimates, not observed occupation counts."
        : isScenario
          ? "These are indicative workforce estimates, not measured vacancies or individual readiness. Demand comes from scenario allocations, not observed hiring."
          : "These are indicative occupation scores, not measured vacancies or individual readiness. Scores do not certify worker skills.");
    if (model.citationLine) append(notes, "p", "report-citation", model.citationLine);
    const methodologyUrl = "https://hygoat.in/workforce-atlas/methodology/";
    const line = append(notes, "p", "report-methodology");
    append(line, "span", "", "Methods and assumptions: ");
    const link = append(line, "a", "", methodologyUrl);
    link.href = methodologyUrl;
    if (model.generatedLine) append(notes, "p", "report-generated", model.generatedLine);

    const pageFooter = append(sheet, "div", "report-page-footer");
    const footerBrand = append(pageFooter, "span", "report-brand");
    append(footerBrand, "span", "report-brand-hy", "Hy");
    append(footerBrand, "span", "report-brand-goat", "GOAT");
    append(pageFooter, "span", "", "India H₂ Workforce Atlas / " + version);
    sheet.insertBefore(pageFooter, sheet.firstChild);
  }

  global.AtlasBriefing = { render: render };
})(window);
