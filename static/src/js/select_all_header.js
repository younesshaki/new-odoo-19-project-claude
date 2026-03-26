/** @odoo-module */

import { patch } from "@web/core/utils/patch";
import { ListRenderer } from "@web/views/list/list_renderer";
import { useService } from "@web/core/utils/hooks";

/**
 * Patches the ListRenderer to handle a "select all" checkbox
 * in the is_selected column header.
 */
patch(ListRenderer.prototype, {
    setup() {
        super.setup(...arguments);
        this.orm = useService("orm");
    },

    async onMrpSelectAll(ev) {
        const checked = ev.target.checked;
        const records = this.props.list?.records || [];
        if (!records.length) return;

        const ids = records.map(r => r.resId).filter(Boolean);
        if (!ids.length) return;

        await this.orm.call(
            'mrp.production',
            'write',
            [ids, { is_selected: checked }]
        );

        // Reload the list to reflect the change
        await this.props.list.model.load();
        this.props.list.model.notify();
    },
});
