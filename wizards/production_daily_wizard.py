from odoo import models, fields, api
from datetime import timedelta


class ProductionDailyWizard(models.TransientModel):
    _name = 'production.daily.wizard'
    _description = 'Production Daily Details'

    date_from = fields.Date(
        string='Date From',
        default=lambda self: fields.Date.today(),
    )
    date_to = fields.Date(
        string='Date To',
        default=lambda self: fields.Date.today() + timedelta(days=1),
    )
    production_ids = fields.Many2many(
        'mrp.production',
        'production_daily_wizard_mrp_rel',
        'wizard_id', 'production_id',
        string='Manufacturing Orders',
    )
    generated = fields.Boolean(default=False)

    def action_generate(self):
        self.ensure_one()
        domain = []
        if self.date_from:
            domain.append(('date_start', '>=', fields.Datetime.to_datetime(self.date_from)))
        if self.date_to:
            domain.append(('date_start', '<', fields.Datetime.to_datetime(self.date_to + timedelta(days=1))))
        productions = self.env['mrp.production'].search(domain)
        # Reset is_selected on all found productions
        productions.write({'is_selected': False})
        self.write({
            'production_ids': [(6, 0, productions.ids)],
            'generated': True,
        })
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'production.daily.wizard',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_print_selected(self):
        self.ensure_one()
        selected = self.production_ids.filtered('is_selected')
        if not selected:
            selected = self.production_ids
        if not selected:
            return False
        wizard = self.env['production.print.wizard'].create({
            'production_ids': [(6, 0, selected.ids)],
        })
        return {
            'name': 'Print Options',
            'type': 'ir.actions.act_window',
            'res_model': 'production.print.wizard',
            'res_id': wizard.id,
            'view_mode': 'form',
            'target': 'new',
        }
