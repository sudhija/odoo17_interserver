{
    'name': 'ISM hotel 4 website ',
    'version': '17.0.1.0',
    'summary': 'Website frontend for ISM Hotel with validations, categories, gallery, and payment methods display',
    'depends': ['website', 'portal', 'sale_management', 'account', 'ism_hotel', 'payment','website_sale'],
    'data': [
        'security/ir.model.access.csv',
        'security/hotel_room_security.xml',
        'views/assets.xml',
        'views/website_hotel_payment_providers.xml',
        'views/website_templates.xml',
        'views/backend_inherit_views.xml',
        'views/backend_menus.xml',
        'views/website_menu.xml',                 
        'views/website_hotel_home.xml',
        'views/website_hotel_room_detail.xml',     
        'data/cron_jobs.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            '/ism_hotel_website_4/static/src/js/hotel_carousel.js',
        ],
    },
    'installable': True,
    'application': False,
}
