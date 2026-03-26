/** @odoo-module */

import { registry } from "@web/core/registry";

/**
 * Downloads a PDF report URL using a hidden anchor tag.
 * This avoids popup blockers that would block window.open().
 */
function downloadUrl(url) {
    const a = document.createElement('a');
    a.href = url;
    a.download = '';
    a.style.display = 'none';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
}

async function mrpMultiPrint(env, action) {
    const urls = (action.params && action.params.report_urls) || [];
    if (!urls.length) return;

    for (let i = 0; i < urls.length; i++) {
        if (i > 0) {
            // Stagger downloads so the browser doesn't block them
            await new Promise(resolve => setTimeout(resolve, 1500));
        }
        downloadUrl(urls[i]);
    }
}

registry.category("actions").add("mrp_multi_print", mrpMultiPrint);
