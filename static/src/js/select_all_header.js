/** @odoo-module */

import { patch } from "@web/core/utils/patch";
import { ListRenderer } from "@web/views/list/list_renderer";
import { useService } from "@web/core/utils/hooks";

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

        // Clear cached records so load() re-fetches from server
        const cache = this.props.list._cache;
        if (cache) {
            for (const id of ids) {
                delete cache[id];
            }
        }
        await this.props.list.load();
        this.props.list.model.notify();
    },
});
