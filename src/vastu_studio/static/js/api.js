// Typed fetch wrappers for local offline /api/* endpoints (zero external URLs).

async function requestJson(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  let body = null;
  try {
    body = await res.json();
  } catch {
    body = { error: `HTTP ${res.status}`, details: [] };
  }
  if (!res.ok) {
    const err = new Error(body.error || body.detail || `Request failed (${res.status})`);
    err.status = res.status;
    err.details = body.details || [];
    throw err;
  }
  return body;
}

export const api = {
  health: () => requestJson("/api/health"),
  presets: () => requestJson("/api/presets"),
  listFixtures: () => requestJson("/api/fixtures"),
  loadFixture: (name) => requestJson(`/api/fixtures/${encodeURIComponent(name)}`),
  validate: (propertyInput, engineConfig = null) =>
    requestJson("/api/validate", {
      method: "POST",
      body: JSON.stringify({ property_input: propertyInput, engine_config: engineConfig }),
    }),
  audit: (propertyInput, engineConfig = null, preset = null) =>
    requestJson("/api/audit", {
      method: "POST",
      body: JSON.stringify({ property_input: propertyInput, engine_config: engineConfig, preset }),
    }),
  analytics: (propertyInput, engineConfig = null, preset = null) =>
    requestJson("/api/analytics", {
      method: "POST",
      body: JSON.stringify({ property_input: propertyInput, engine_config: engineConfig, preset }),
    }),
  renderBlueprintPdf: (pdfBase64, page = 1) =>
    requestJson("/api/blueprint/render-pdf", {
      method: "POST",
      body: JSON.stringify({ pdf_base64: pdfBase64, page }),
    }),
  compare: (propertyInput, presets, overrides = null) =>
    requestJson("/api/compare", {
      method: "POST",
      body: JSON.stringify({ property_input: propertyInput, presets, overrides }),
    }),
  whatIf: (propertyInput, mutations, engineConfig = null, preset = null) =>
    requestJson("/api/what-if", {
      method: "POST",
      body: JSON.stringify({ property_input: propertyInput, mutations, engine_config: engineConfig, preset }),
    }),
  ayadi: (payload) => requestJson("/api/ayadi", { method: "POST", body: JSON.stringify(payload) }),
  ruleDetail: (ruleId) => requestJson(`/api/rules/${encodeURIComponent(ruleId)}`),
  explainStatus: () => requestJson("/api/explain/status"),
  testLlmConnection: (llmConfig = null) =>
    requestJson("/api/explain/test-connection", {
      method: "POST",
      body: JSON.stringify({ llm_config: llmConfig }),
    }),
  explainAudit: (auditReport, opts = {}) =>
    requestJson("/api/explain", {
      method: "POST",
      body: JSON.stringify({
        audit_report: auditReport,
        focus_type: opts.focusType || null,
        focus_id: opts.focusId || null,
        mode: opts.mode || "deterministic",
        llm_config: opts.llmConfig || null,
      }),
    }),
  explainChat: (question, auditReport, opts = {}) =>
    requestJson("/api/explain/chat", {
      method: "POST",
      body: JSON.stringify({
        question,
        audit_report: auditReport,
        mode: opts.mode || "deterministic",
        history: opts.history || null,
        llm_config: opts.llmConfig || null,
      }),
    }),
  fetchGlossary: () => requestJson("/api/glossary"),
  validateProject: (project) =>
    requestJson("/api/projects/validate", { method: "POST", body: JSON.stringify({ project }) }),
  catalog: () => requestJson("/api/catalog"),
  placementRecommend: (propertyInput, itemCode, engineConfig = null) =>
    requestJson("/api/placement/recommend", {
      method: "POST",
      body: JSON.stringify({ property_input: propertyInput, item_code: itemCode, engine_config: engineConfig }),
    }),
  placementAuto: (propertyInput, itemCodes, engineConfig = null) =>
    requestJson("/api/placement/auto", {
      method: "POST",
      body: JSON.stringify({ property_input: propertyInput, item_codes: itemCodes, engine_config: engineConfig }),
    }),
};
