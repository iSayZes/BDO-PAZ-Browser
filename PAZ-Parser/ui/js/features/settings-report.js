"use strict";

import { t } from "../core/i18n.js";

// Create report under Log file in the Settings (`CoverageMixin` in api/bdo_api_coverage.py).
// The report goes on when the Settings close, so the state lives here and not in the button.
export const settingsReportMethods = {
  _isReportRunning: false,

  async toggleCoverageReport() {
    if (this._isReportRunning) {
      await window.pywebview.api.cancel_coverage_report();
      return;
    }
    this._setReportRunning(true);
    this._showReportResult("");
    const result = await window.pywebview.api.start_coverage_report();
    if (!result?.ok) this.onCoverageDone(result ?? {});
  },

  onCoverageProgress(done, total) {
    this._showReportResult(t("settings.reportProgress", { done: done.toLocaleString(), total: total.toLocaleString() }));
  },

  onCoverageDone({ ok, path, cancelled, error }) {
    this._setReportRunning(false);
    const outcome = ok ? t("settings.reportSaved", { path }) : cancelled ? t("settings.reportCancelled") : "";
    this._showReportResult([outcome, error].filter(Boolean).join(" "));
  },

  _setReportRunning(isRunning) {
    this._isReportRunning = isRunning;
    const button = document.getElementById("settings-report");
    button.dataset.i18n = isRunning ? "settings.cancelReport" : "settings.createReport";
    button.textContent = t(button.dataset.i18n);
  },

  _showReportResult(text) {
    document.getElementById("settings-report-result").textContent = text;
  },
};
