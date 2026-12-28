"use strict";

import { t } from "./i18n.js";
import { element } from "./dom.js";
import { iconElement } from "./icons.js";

// Opens a dialog in the frame every dialog shares (css/20-settings-modal.css).
// `body` is an element, `actions` are {label, value, isPrimary, isDanger}; a
// click on one closes the dialog with its value. Returns {close, closed}:
// `closed` resolves with the picked value, null for Escape or the X.
export function openDialog({ title, body, actions = [], className = "" }) {
  const overlay = element("div", "settings-overlay");
  const modal = element("div", `settings-modal app-dialog ${className}`.trim());
  modal.setAttribute("role", "dialog");
  modal.setAttribute("aria-modal", "true");
  modal.setAttribute("aria-label", title);
  const header = element("div", "settings-header");
  const closeButton = element("button", "settings-close icon-button");
  closeButton.title = t("settings.close");
  closeButton.setAttribute("aria-label", t("settings.close"));
  closeButton.append(iconElement("close"));
  header.append(element("h1", "", title), closeButton);
  const content = element("div", "app-dialog-body");
  content.append(body);
  modal.append(header, content);
  overlay.append(modal);

  let resolve;
  const closed = new Promise((done) => { resolve = done; });
  const onKey = (event) => {
    // Only the top dialog closes.
    if (event.key === "Escape" && overlay === [...document.querySelectorAll(".settings-overlay:not([hidden])")].at(-1)) close(null);
  };
  function close(value) {
    document.removeEventListener("keydown", onKey);
    overlay.remove();
    resolve(value);
  }
  closeButton.addEventListener("click", () => close(null));
  document.addEventListener("keydown", onKey);

  if (actions.length > 0) {
    const footer = element("div", "settings-footer");
    for (const { label, value, isPrimary, isDanger } of actions) {
      const button = element("button", isPrimary ? "btn-primary" : isDanger ? "btn-danger" : "", label);
      button.addEventListener("click", () => close(value));
      footer.append(button);
    }
    modal.append(footer);
  }
  document.body.append(overlay);
  (modal.querySelector("input, .btn-primary") ?? closeButton).focus();
  return { close, closed };
}

// Paragraphs of text as a dialog body.
export function textBody(...paragraphs) {
  const body = element("div", "app-dialog-text");
  for (const text of paragraphs) body.append(element("p", "", text));
  return body;
}
