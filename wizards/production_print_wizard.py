from odoo import models, fields


class ProductionPrintWizard(models.TransientModel):
    _name = 'production.print.wizard'
    _description = 'Production Print Wizard'

    production_ids = fields.Many2many(
        'mrp.production',
        string='Manufacturing Orders'
    )
    production_sheet = fields.Boolean('Production Sheet', default=True)
    delivery_note = fields.Boolean('Delivery Note')
    product_label = fields.Boolean('Product Label')

    def action_validate(self):
        self.ensure_one()
        if not self.production_ids:
            return False

        report_xmlids = []
        if self.production_sheet:
            report_xmlids.append('mrp_custom_print.report_production_sheet')
        if self.delivery_note:
            report_xmlids.append('mrp_custom_print.report_delivery_note')
        if self.product_label:
            report_xmlids.append('mrp_custom_print.report_product_label')

        if not report_xmlids:
            return False

        report_urls = []
        ids_str = ','.join(str(i) for i in self.production_ids.ids)
        for xmlid in report_xmlids:
            report = self.env.ref(xmlid)
            url = '/report/pdf/%s/%s' % (report.report_name, ids_str)
            report_urls.append(url)

        return {
            'type': 'ir.actions.client',
            'tag': 'mrp_multi_print',
            'params': {
                'report_urls': report_urls,
            },
        }
