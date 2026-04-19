/** @odoo-module */

import { registry } from "@web/core/registry";

/**
 * Client action that downloads multiple PDF reports in sequence using
 * Odoo's native report action handler.
 *
 * For single reports, the wizard returns ir.actions.report directly,
 * so this client action only fires when multiple report types are
 * selected (e.g. Production Sheet + Delivery Note + Product Label).
 *
 * Each report is dispatched via env.services.action.doAction() which
 * handles wkhtmltopdf checking, UI blocking, and the actual download
 * through /report/download — the same path Odoo uses everywhere.
 */
async function mrpMultiPrint(env, action) {
    const reports = (action.params && action.params.report_actions) || [];
    if (!reports.length) return;

    for (const r of reports) {
        await env.services.action.doAction({
            type: "ir.actions.report",
            report_type: r.report_type,
            report_name: r.report_name,
            context: {
                active_ids: r.active_ids,
            },
        });
    }
}

registry.category("actions").add("mrp_multi_print", mrpMultiPrint);
