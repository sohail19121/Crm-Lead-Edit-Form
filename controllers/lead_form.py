from odoo import http
from odoo.http import request

class LeadFormController(http.Controller):

    @http.route(['/lead/edit/<string:token>'], type='http', auth='public', website=True, csrf = False)
    def edit_lead(self, token, **kwargs):
        lead = request.env['crm.lead'].sudo().search([('edit_token', '=', token)], limit=1)
        if not lead:
            return request.render('crm_lead_public_edit.lead_invalid_link_template')

        if request.httprequest.method == 'POST':
            lead.sudo().write({
                'name': kwargs.get('name'),
                'email_from': kwargs.get('email_from'),
                'phone': kwargs.get('phone'),
                'edit_token': False,
            })
            return request.render('crm_lead_public_edit.lead_edit_template_thankyou' , {'lead': lead})

        return request.render('crm_lead_public_edit.lead_edit_template', {'lead': lead})

