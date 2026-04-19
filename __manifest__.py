{
    'name': 'MRP Custom Print',
    'version': '19.0.1.4.0',
    'category': 'Manufacturing',
    'summary': 'Adds Print button and Select All to Manufacturing Orders',
    'author': 'Custom',
    'depends': ['mrp'],
    'data': [
        'security/ir.model.access.csv',
        'wizards/production_print_wizard.xml',
        'wizards/production_daily_wizard.xml',
        'views/mrp_production_views.xml',
        'reports/production_print_reports.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'mrp_custom_print/static/src/css/mrp_custom.css',
            'mrp_custom_print/static/src/js/multi_print.js',
            'mrp_custom_print/static/src/js/select_all_header.js',
            'mrp_custom_print/static/src/xml/production_list.xml',
        ],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
