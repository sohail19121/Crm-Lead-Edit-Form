{
    'name': 'CRM Lead Public Edit',
    'version': '1.0',
    'category': 'CRM',
    'summary': 'Allow external users to edit leads via a secure link',
    'depends': ['crm', 'website'],
    'data': [
        'views/lead_edit_template.xml',
        'views/lead_email_template.xml',
        "views/crm_lead_views.xml",
    ],
    'installable': True,
    'application': False,
}
