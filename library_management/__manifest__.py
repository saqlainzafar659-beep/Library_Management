# -*- coding: utf-8 -*-
{
    # Human-readable name shown in Apps / module list.
    'name': 'Library Management',

    # Short description of what this module does.
    'summary': 'Simple module to manage library books',

    # Longer description (optional; can also point to a README).
    'description': """
        Library Management
        ==================
        Manage books with name, author, ISBN, and issue status.
    """,

    # Who maintains this module.
    'author': 'Your Name',

    # Module category in the Apps list.
    'category': 'Education',

    # Module version (major.minor.patch style is common).
    'version': '17.0.1.0.0',

    # Technical modules this one depends on.
    # 'base' is always required; it provides core Odoo models and UI.
    'depends': ['base'],

    # Data files loaded when the module is installed or updated.
    # Order matters: security before views, views before menus that use them.
    'data': [
        'security/ir.model.access.csv',
        'views/library_views.xml',
    ],

    # False = custom/local module (not published on Odoo Apps Store).
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
