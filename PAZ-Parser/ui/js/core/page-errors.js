"use strict";

// Sends uncaught script errors to the app's log file (app_log.py).
function report(message) {
  // Missing until pywebview is ready. A failed report must not raise another one.
  window.pywebview?.api?.log_page_error?.(message)?.catch?.(() => {});
}

// The stack starts with the error's own text.
function describe(error, fallback) {
  return error?.stack || String(error ?? fallback);
}

export function installPageErrorLog() {
  window.addEventListener("error", (event) =>
    report(describe(event.error, `${event.message} (${event.filename}:${event.lineno})`)),
  );
  window.addEventListener("unhandledrejection", (event) => report(describe(event.reason, "Unhandled rejection")));
}
