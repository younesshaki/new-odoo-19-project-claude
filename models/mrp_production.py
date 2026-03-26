from odoo import models, fields, api


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    is_selected = fields.Boolean(string='Selected', default=False)

    def action_open_print_wizard(self):
        """Opens the print wizard for selected manufacturing orders."""
        self.ensure_one()
        lines_data = self._get_print_lines_data()
        wizard = self.env['production.print.wizard'].create({
            'production_ids': [(6, 0, self.ids)],
        })
        return {
            'name': 'Print Options',
            'type': 'ir.actions.act_window',
            'res_model': 'production.print.wizard',
            'res_id': wizard.id,
            'view_mode': 'form',
            'target': 'new',
        }

    def _get_print_lines_data(self):
        lines = []
        for rec in self:
            lines.append({
                'product_name': rec.product_id.display_name or '',
                'quantity': rec.product_qty,
                'mrp_name': rec.name,
                'priority': rec.priority or 'normal',
            })
        return lines
