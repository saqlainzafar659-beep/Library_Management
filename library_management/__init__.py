# Root package initializer for the library_management module.
# Odoo loads this first and imports the models package so Python
# registers our LibraryBook model when the module starts.
from . import models
