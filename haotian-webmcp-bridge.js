/**
 * Lee Family ENT Clinic (李家耳鼻喉科診所) - Standalone WebMCP Bridge (Chrome 149+ AI Agent Standard)
 * Progressive enhancement wrapper for document.modelContext / navigator.modelContext.
 */
(function () {
  'use strict';
  if (typeof window === 'undefined') return;
  window.addEventListener('DOMContentLoaded', function () {
    var tools = window.__LIJIA_WEBMCP_TOOLS__;
    var ctx = document.modelContext || navigator.modelContext;
    if (tools && ctx && typeof ctx.registerTool === 'function') {
      Object.keys(tools).forEach(function (name) {
        try { ctx.registerTool(tools[name]); } catch (err) {}
      });
    }
  });
})();
