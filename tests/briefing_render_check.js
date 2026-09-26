'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

class Element {
  constructor(tag, document) {
    this.tagName = tag;
    this.ownerDocument = document;
    this.children = [];
    this.className = '';
    this.style = {};
    this.value = '';
    this.classList = { add: (name) => { this.className += ' ' + name; } };
  }

  set textContent(value) {
    this.value = String(value);
    this.children = [];
  }

  get textContent() {
    return this.value + this.children.map((child) => child.textContent).join('');
  }

  get firstChild() { return this.children[0]; }
  appendChild(child) { this.children.push(child); return child; }
  insertBefore(child, before) {
    const index = this.children.indexOf(before);
    this.children.splice(index < 0 ? this.children.length : index, 0, child);
    return child;
  }
}

const document = { createElement: (tag) => new Element(tag, document) };
const sandbox = { window: {} };
const source = fs.readFileSync(path.join(__dirname, '..', 'web', 'briefing.js'), 'utf8');
vm.runInNewContext(source, sandbox);

function render(model) {
  const sheet = document.createElement('section');
  sandbox.window.AtlasBriefing.render(sheet, model);
  return sheet;
}

function find(root, className) {
  const matches = [];
  function visit(element) {
    if (element.className.split(/\s+/).includes(className)) matches.push(element);
    element.children.forEach(visit);
  }
  visit(root);
  return matches;
}

function gapValues(sheet) {
  return Object.fromEntries(find(sheet, 'report-gap-number').map((item) =>
    [item.children[0].textContent, item.children[1].textContent]));
}

const base = {
  mode: 'scenario', viewTier: 'focus', scopeLabel: 'H₂-ready focus: 5 of 64 Atlas occupations',
  scopeCount: 5, totalOccupationCount: 64, sectorCount: 2, h2ReadyCount: 5,
  regionLabel: 'All India (National)', scenarioLabel: '5 MT by 2030 (Mixed)',
  targetMt: 10, targetCustomized: true, year: 2030,
  demandRows: [{ title: 'Operator', nco_code: '1001', demand: 500, phase_dominant: 'operations' }],
  phaseTotals: [{ phase: 'operations', headcount: 500 }],
};

const scenario = render(base);
assert.equal(find(scenario, 'report-scope-label')[0].textContent, 'Scope');
assert.equal(find(scenario, 'report-scope-value')[0].textContent, base.scopeLabel);
assert.match(scenario.textContent, /Scenario preset \(target customized\)/);
assert.match(scenario.textContent, /10\.0 MT/);
assert.match(scenario.textContent, /Modeled workers/);
assert.doesNotMatch(scenario.textContent, /<script|undefined/);

const summary = {
  supply_total: 300, demand_total: 250, gap_total: 50,
  covered_count: 2, uncovered_count: 1, uncovered_demand: 500,
  shortage_count: 1, shortage_total: 100,
};
const surplus = render({ ...base, mode: 'gap', gapSummary: summary });
const surplusValues = gapValues(surplus);
assert.equal(surplusValues['Estimated surplus'], '50');
assert.equal(surplusValues['Shortage occupations'], '1');
assert.equal(surplusValues['Total estimated shortage'], '100');
assert.match(surplus.textContent, /2 of 3 occupations have supply estimates/);
assert.match(surplus.textContent, /modeled demand of 500 workers is excluded/);

const shortage = render({ ...base, mode: 'gap', gapSummary: { ...summary, gap_total: -125 } });
assert.equal(gapValues(shortage)['Estimated shortage'], '125');
assert.doesNotMatch(shortage.textContent, /Estimated surplus/);

const balanced = render({ ...base, mode: 'gap', gapSummary: { ...summary, gap_total: 0 } });
assert.equal(gapValues(balanced).Balanced, '0');

const allUncovered = render({ ...base, mode: 'gap', gapSummary: {
  ...summary, covered_count: 0, uncovered_count: 3, gap_total: 0,
} });
assert.equal(gapValues(allUncovered)['Net comparison unavailable'], 'Not available');
assert.equal(gapValues(allUncovered)['Estimated supply (covered occupations)'], 'Not available');
assert.equal(gapValues(allUncovered)['Total estimated shortage'], 'Not available');
assert.doesNotMatch(allUncovered.textContent, /Balanced/);

const unknown = render({ ...base, mode: 'gap', gapSummary: { ...summary, gap_total: NaN } });
assert.equal(gapValues(unknown)['Net comparison unavailable'], 'Not available');

const missingSupply = render({ ...base, mode: 'gap', gapSummary: { ...summary, supply_total: null } });
assert.equal(gapValues(missingSupply)['Net comparison unavailable'], 'Not available');

const absent = render({ ...base, mode: 'gap', gapSummary: null });
assert.equal(gapValues(absent)['Net comparison unavailable'], 'Not available');

process.stdout.write('briefing renderer checks passed\n');
