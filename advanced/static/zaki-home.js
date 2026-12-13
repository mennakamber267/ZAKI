/* Patch 02: direct access to already implemented Studio views. No network calls. */
(() => {
  'use strict';
  const dialog = document.getElementById('zakiStudio');
  const launch = document.getElementById('zakiStudioOpen');
  if (!dialog || !launch) return;
  let origin = null;
  document.addEventListener('click', (event) => {
    const button = event.target.closest('button[data-zh-open]');
    if (!button) return;
    const tab = Array.from(dialog.querySelectorAll('[data-zs-tab]')).find(t => t.dataset.zsTab === button.dataset.zhOpen);
    if (!tab) return;
    origin = button;
    if (!dialog.open) launch.click();
    if (!dialog.open) { origin = null; return; }
    tab.click();
    tab.focus({preventScroll:true});
    tab.scrollIntoView({block:'nearest',inline:'nearest'});
  });
  dialog.addEventListener('close', () => {
    const previous = origin; origin = null;
    if (previous?.isConnected && document.activeElement !== document.getElementById("message")) previous.focus({preventScroll:true});
  });
})();
