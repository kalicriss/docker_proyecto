{
    'name': 'Hola Mundo',
    'version': '17.0.1.0.0',
    'category': 'Tools',
    'summary': 'Mi primer módulo Odoo 17 - Hola Mundo',
    'description': """
        Un módulo simple de Hola Mundo para Odoo 17
    """,
    'author': 'Cristian Hidalgo',
    'website': 'https://www.Hidalgo.com',
    'depends': ['base', 'admin'],  # ← AGREGAR 'mail' AQUÍ
    'data': [
        'security/ir.model.access.csv',
        'views/hola_mundo_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}