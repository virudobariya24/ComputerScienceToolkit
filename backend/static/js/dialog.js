/**
 * Shared Dialog helper for templates/common/dialog.html.
 */
const DialogHelper = (function () {
  function open(id) {
    const el = document.getElementById(id || 'common-dialog');
    if (el) el.classList.remove('hidden');
  }

  function close(id) {
    const el = document.getElementById(id || 'common-dialog');
    if (el) el.classList.add('hidden');
  }

  return { open: open, close: close };
})();

window.DialogHelper = DialogHelper;
