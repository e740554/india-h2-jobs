'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const PROJECT_ROOT = path.join(__dirname, '..');
const modelDir = path.join(PROJECT_ROOT, 'model');
const docsDir = path.join(PROJECT_ROOT, 'docs');
const webTemplatePath = path.join(PROJECT_ROOT, 'web', 'main.js.template');

const archetypes = JSON.parse(fs.readFileSync(path.join(modelDir, 'archetypes.json'), 'utf8'));
const scenarios = JSON.parse(fs.readFileSync(path.join(modelDir, 'scenarios.json'), 'utf8'));
const clusters = JSON.parse(fs.readFileSync(path.join(modelDir, 'clusters.json'), 'utf8'));
const pathways = JSON.parse(fs.readFileSync(path.join(modelDir, 'pathways.json'), 'utf8'));
const occupations = JSON.parse(fs.readFileSync(path.join(docsDir, 'occupations.json'), 'utf8')).occupations;

function loadRuntime() {
  const source = fs.readFileSync(webTemplatePath, 'utf8');
  const sandbox = {
    console,
    module: { exports: {} },
    exports: {},
    setTimeout,
    clearTimeout,
    URL,
  };
  sandbox.globalThis = sandbox;
  vm.runInNewContext(source, sandbox, { filename: webTemplatePath });
  return sandbox.module.exports || sandbox.H2AtlasRuntime;
}

const runtime = loadRuntime();

function findScenario(scenarioId) {
  const scenario = scenarios.find(item => item.id === scenarioId);
  if (!scenario) {
    throw new Error(`Unknown scenario: ${scenarioId}`);
  }
  return scenario;
}

function getScenarioPipeline(scenarioId, targetMtOverride) {
  const scenario = findScenario(scenarioId);
  const targetMt = targetMtOverride == null ? Number(scenario.target_mt || 0) : Number(targetMtOverride);
  const demandRecords = runtime.computeScenarioDemandRecords(
    scenario,
    targetMt,
    archetypes,
    occupations
  );
  const clusterRecords = runtime.distributeDemandByCluster(demandRecords, clusters);
  const timeline = runtime.computeTimeline(
    clusterRecords,
    Number(scenario.start_year || scenario.target_year || 0),
    Number(scenario.target_year || scenario.start_year || 0),
    archetypes,
    Number(scenario.target_year || scenario.start_year || 0) + 5
  );
  return { scenario, targetMt, demandRecords, clusterRecords, timeline };
}

function sortObjectEntries(input) {
  const output = {};
  for (const key of Object.keys(input).sort()) {
    output[key] = input[key];
  }
  return output;
}

function normaliseDemand(records) {
  return sortObjectEntries(runtime.aggregateDemandByOccupation(records));
}

function normaliseSingleArchetypeDemand(targetMt) {
  const records = runtime.computeDemandRecords(Number(targetMt), archetypes[0], occupations);
  const aggregated = normaliseDemand(records);
  const output = {};
  for (const occupationId of Object.keys(aggregated)) {
    const record = aggregated[occupationId];
    if (occupationId === '__unallocated__') {
      continue;
    }
    output[occupationId] = {
      demand: Number(record.demand || 0),
      phases: sortObjectEntries(record.phases || {}),
    };
  }
  return output;
}

function normaliseClusterRecords(records) {
  return records
    .map(record => ({
      occupation_id: record.occupation_id,
      archetype_id: record.archetype_id,
      nco_group: record.nco_group,
      phase: record.phase,
      demand: Number(record.demand || 0),
      allocation_weight: Number(record.allocation_weight || 0),
      source: record.source || '',
      source_type: record.source_type || '',
      cluster_id: record.cluster_id,
      cluster_name: record.cluster_name,
      state: record.state || '',
    }))
    .sort((left, right) => {
      const leftKey = [
        left.cluster_id,
        left.occupation_id || '',
        left.archetype_id || '',
        left.nco_group || '',
        left.phase || '',
      ].join('|');
      const rightKey = [
        right.cluster_id,
        right.occupation_id || '',
        right.archetype_id || '',
        right.nco_group || '',
        right.phase || '',
      ].join('|');
      return leftKey.localeCompare(rightKey);
    });
}

function countFullSnapshotRows(scenarioId, targetMtOverride) {
  const pipeline = getScenarioPipeline(scenarioId, targetMtOverride);
  const rows = runtime.buildFullSnapshotRows(
    runtime.buildOccupationIndex(occupations),
    pipeline.timeline,
    clusters,
    pathways,
    runtime.buildSupplyLookup(occupations)
  );
  return {
    count: rows.length,
    headers: runtime.EXPORT_HEADERS,
  };
}

function parseJsonArg(raw) {
  return raw ? JSON.parse(raw) : {};
}

// Fixture: 3 clusters (2 in Gujarat, 1 in Odisha) with a mix of occupations,
// including an __unallocated__ bucket that must be excluded from totals.
function buildStateSummaryFixture() {
  const clustersFixture = {
    clusters: [
      { id: 'c1', name: 'Cluster One', state: 'Gujarat' },
      { id: 'c2', name: 'Cluster Two', state: 'Gujarat' },
      { id: 'c3', name: 'Cluster Three', state: 'Odisha' },
    ],
    states: [
      { id: 'GJ', name: 'Gujarat' },
      { id: 'OD', name: 'Odisha' },
    ],
  };
  const yearSnapshot = {
    c1: {
      'OCC-1': { construction: 10, commissioning: 5, operations: 5, total: 20 },
      'OCC-2': { construction: 1, commissioning: 1, operations: 1, total: 3 },
      __unallocated__: { construction: 100, commissioning: 0, operations: 0, total: 100 },
    },
    c2: {
      'OCC-1': { construction: 5, commissioning: 0, operations: 0, total: 5 },
    },
    c3: {
      'OCC-3': { construction: 2, commissioning: 2, operations: 2, total: 6 },
    },
  };
  const occupationIndex = {
    'OCC-1': { id: 'OCC-1', title: 'Electrician' },
    'OCC-2': { id: 'OCC-2', title: 'Welder' },
    'OCC-3': { id: 'OCC-3', title: 'Technician' },
  };
  return { clustersFixture, yearSnapshot, occupationIndex };
}

function runStateSummaryFixture() {
  const fixture = buildStateSummaryFixture();
  const rows = runtime.buildStateSummaryRows(fixture.yearSnapshot, fixture.clustersFixture, fixture.occupationIndex);
  const gujaratRow = rows.find(row => row.state === 'Gujarat');
  const gujaratRegionTotal = runtime.summariseSnapshot(
    runtime.aggregateRegionSnapshot(fixture.yearSnapshot, runtime.STATE_PREFIX + 'Gujarat', fixture.clustersFixture)
  ).totalDemand;
  return {
    rows: rows,
    headers: runtime.STATE_SUMMARY_HEADERS,
    gujaratRowTotal: gujaratRow ? gujaratRow.demand_total : null,
    gujaratRegionTotal: gujaratRegionTotal,
  };
}

// Cross-checks buildStateSummaryRows against the real cluster/state data and a
// real scenario timeline: every state row's demand_total must equal what
// selecting that state in the UI (aggregateRegionSnapshot + summariseSnapshot)
// would show on screen. The hand-authored fixture above cannot catch a
// rounding/reconciliation divergence because its totals are hand-consistent
// by construction; this check runs against production data instead.
function runStateSummaryRealCheck(scenarioId) {
  const pipeline = getScenarioPipeline(scenarioId);
  const yearKey = String(pipeline.scenario.target_year);
  const yearSnapshot = pipeline.timeline[yearKey] || {};
  const occupationIndex = runtime.buildOccupationIndex(occupations);
  const rows = runtime.buildStateSummaryRows(yearSnapshot, clusters, occupationIndex);
  const stateRows = rows.filter(row => row.state !== '_note');
  const mismatches = [];
  for (const row of stateRows) {
    const regionTotal = runtime.summariseSnapshot(
      runtime.aggregateRegionSnapshot(yearSnapshot, runtime.STATE_PREFIX + row.state, clusters)
    ).totalDemand;
    if (regionTotal !== row.demand_total) {
      mismatches.push({ state: row.state, rowTotal: row.demand_total, regionTotal: regionTotal });
    }
  }
  return { stateCount: stateRows.length, mismatches: mismatches };
}

function run() {
  const command = process.argv[2] || 'demand';
  let output;

  if (command === 'demand') {
    output = normaliseSingleArchetypeDemand(process.argv[3] || '5');
  } else if (command === 'cluster') {
    output = normaliseClusterRecords(getScenarioPipeline(process.argv[3], process.argv[4]).clusterRecords);
  } else if (command === 'timeline') {
    output = getScenarioPipeline(process.argv[3], process.argv[4]).timeline;
  } else if (command === 'dominant-phase') {
    output = runtime.dominantPhase(parseJsonArg(process.argv[3]));
  } else if (command === 'suggested-cluster') {
    output = runtime.getSuggestedClusterId(
      process.argv[3] || '',
      process.argv[4] ? parseJsonArg(process.argv[4]) : clusters
    );
  } else if (command === 'full-snapshot-row-count') {
    output = countFullSnapshotRows(process.argv[3], process.argv[4]);
  } else if (command === 'state-summary-fixture') {
    output = runStateSummaryFixture();
  } else if (command === 'state-summary-real-check') {
    output = runStateSummaryRealCheck(process.argv[3] || 'nghm_5mt_2030_mix');
  } else if (command === 'gap-supply-coverage') {
    output = runtime.hasGapSupplyCoverage(parseJsonArg(process.argv[3]));
  } else if (command === 'briefing-gap-summary') {
    const input = parseJsonArg(process.argv[3]);
    output = runtime.summarizeBriefingGaps(input.occupations || [], input.gapResults || {});
  } else if (command === 'briefing-scope-label') {
    output = runtime.buildBriefingScopeLabel(parseJsonArg(process.argv[3]));
  } else if (command === 'briefing-model') {
    output = runtime.buildBriefingModel(parseJsonArg(process.argv[3]));
  } else if (command === 'export-headers') {
    output = runtime.EXPORT_HEADERS;
  } else if (command === 'csv-escape') {
    output = runtime.escapeCsvValue(process.argv[3]);
  } else if (command === 'scroll-behavior') {
    output = runtime.getScrollBehavior(process.argv[3] === 'true');
  } else if (command === 'asset-url') {
    output = runtime.resolveAssetUrl(process.argv[3], process.argv[4]);
  } else if (command === 'pathways') {
    output = runtime.getPathwaysForOccupation(
      process.argv[3],
      pathways,
      process.argv[4] || 'both'
    );
  } else if (command === 'gap-record') {
    output = runtime.buildGapRecord(
      Number(process.argv[3]),
      Number(process.argv[4]),
      Number(process.argv[5])
    );
  } else if (command === 'custom-demand-total') {
    const input = parseJsonArg(process.argv[3]);
    const records = runtime.computeDemandRecords(
      Number(input.target_mt || 0),
      input.archetype || {},
      input.occupations || []
    );
    output = records.reduce((total, record) => total + Number(record.demand || 0), 0);
  } else if (command === 'custom-clustered-timeline-total') {
    const input = parseJsonArg(process.argv[3]);
    const clustered = runtime.computeTimeline(
      input.records || [],
      Number(input.start_year),
      Number(input.target_year),
      input.archetypes || [],
      Number(input.target_year)
    );
    const national = runtime.computeTimeline(
      (input.records || []).map(record => {
        const copy = { ...record };
        delete copy.cluster_id;
        return copy;
      }),
      Number(input.start_year),
      Number(input.target_year),
      input.archetypes || [],
      Number(input.target_year)
    );
    const year = String(input.year);
    output = {
      national: Number(national[year]['OCC-1'].construction || 0),
      clustered: Object.keys(clustered[year]).reduce((total, clusterId) => {
        return total + Number(clustered[year][clusterId]['OCC-1'].construction || 0);
      }, 0),
    };
  } else if (command === 'search-match') {
    const input = parseJsonArg(process.argv[3]);
    output = runtime.filterBySearch(input.occupations || [], input.query).map(occupation => occupation.id);
  } else if (command === 'escalation-target') {
    output = runtime.getEscalationTarget(parseJsonArg(process.argv[3]));
  } else if (command === 'parse-lens') {
    var lensWhitelist = { maritime: 'Shipping' };
    var raw = process.argv[3] || '';
    var sector = raw ? lensWhitelist[String(raw).toLowerCase()] : null;
    output = sector ? { lens: String(raw).toLowerCase(), sector: sector } : null;
  } else {
    throw new Error(`Unknown command: ${command}`);
  }

  process.stdout.write(JSON.stringify(output, null, 2));
}

run();
