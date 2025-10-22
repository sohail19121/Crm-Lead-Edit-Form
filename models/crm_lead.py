from odoo import models, fields, api
import uuid


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    edit_token = fields.Char(string="Edit Token", copy=False)

    def generate_edit_token(self):
        for lead in self:
            if not lead.edit_token:
                lead.edit_token = str(uuid.uuid4())
    def action_send_edit_link(self):
        self.generate_edit_token()
        template = self.env.ref('crm_lead_public_edit.lead_edit_email_template')
        template.send_mail(self.id, force_send=True)
