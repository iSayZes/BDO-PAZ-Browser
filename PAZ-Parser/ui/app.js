"use strict";

import { app } from "./js/core/state.js";
import { initMethods } from "./js/features/init.js";
import { folderMethods } from "./js/features/folder.js";
import { treeMethods } from "./js/features/tree.js";
import { detailsMethods } from "./js/features/details.js";
import { searchMethods } from "./js/features/search.js";
import { extractionMethods } from "./js/features/extraction.js";
import { previewPagingMethods } from "./js/features/preview-paging.js";
import { statusMethods } from "./js/features/status.js";
import { tableMethods } from "./js/features/table.js";
import { tableColumnMethods } from "./js/features/table-columns.js";
import { tablePinMethods } from "./js/features/table-pins.js";
import { dividerMethods } from "./js/features/dividers.js";
import { setupMethods } from "./js/features/setup.js";
import { historyMethods } from "./js/features/history.js";
import { helperMethods } from "./js/core/helpers.js";
import { tabSearchMethods } from "./js/features/tab-search.js";
import { globalSearchMethods } from "./js/features/global-search.js";
import { settingsMethods } from "./js/features/settings.js";
import { settingsCacheMethods } from "./js/features/settings-caches.js";
import { settingsReportMethods } from "./js/features/settings-report.js";
import { iconPreviewMethods } from "./js/features/icon-preview.js";
import { locWarningMethods } from "./js/features/loc-warning.js";
import { appUpdateMethods } from "./js/features/app-update.js";
import { handlerUpdateMethods } from "./js/features/handler-update.js";
import { previewViewMethods } from "./js/features/preview-views.js";
import { modelViewMethods } from "./js/features/model-view.js";
import { viewMethods } from "./js/features/views.js";
import { mapViewMethods } from "./js/features/map-view.js";
import { mapPinMethods } from "./js/features/map-pins.js";
import { mapNodeMethods } from "./js/features/map-nodes.js";
import { mapFilterMethods } from "./js/features/map-filters.js";
import { knowledgeViewMethods } from "./js/features/knowledge-view.js";
import { knowledgeTreeMethods } from "./js/features/knowledge-tree.js";
import { knowledgeDetailMethods } from "./js/features/knowledge-detail.js";
import { knowledgeGradeMethods } from "./js/features/knowledge-grades.js";
import { mapKnowledgeMethods } from "./js/features/map-knowledge.js";
import { editTabMethods } from "./js/features/edit-tab.js";
import { editRowMethods } from "./js/features/edit-rows.js";
import { editFormMethods } from "./js/features/edit-form.js";
import { editDialogMethods } from "./js/features/edit-dialogs.js";
import { repackMethods } from "./js/features/repack.js";
import { installPageErrorLog } from "./js/core/page-errors.js";
import { installProfiler } from "./js/core/profiler.js";
import { installIconSprite } from "./js/core/icons.js";

Object.assign(
  app,
  initMethods,
  folderMethods,
  treeMethods,
  detailsMethods,
  searchMethods,
  extractionMethods,
  previewPagingMethods,
  statusMethods,
  tableMethods,
  tableColumnMethods,
  tablePinMethods,
  dividerMethods,
  setupMethods,
  historyMethods,
  helperMethods,
  tabSearchMethods,
  globalSearchMethods,
  settingsMethods,
  settingsCacheMethods,
  settingsReportMethods,
  iconPreviewMethods,
  locWarningMethods,
  appUpdateMethods,
  handlerUpdateMethods,
  previewViewMethods,
  modelViewMethods,
  viewMethods,
  mapViewMethods,
  mapPinMethods,
  mapNodeMethods,
  mapFilterMethods,
  mapKnowledgeMethods,
  knowledgeViewMethods,
  knowledgeTreeMethods,
  knowledgeDetailMethods,
  knowledgeGradeMethods,
  editTabMethods,
  editRowMethods,
  editFormMethods,
  editDialogMethods,
  repackMethods,
);

installPageErrorLog();
installProfiler(app);
installIconSprite();

window.app = app;
window.addEventListener("pywebviewready", () => app.init());
