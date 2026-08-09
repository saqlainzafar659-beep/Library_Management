# -*- coding: utf-8 -*-
import requests

from odoo import models, fields
from odoo.exceptions import UserError


class LibraryBook(models.Model):
    """Represents a book in the library catalogue."""

    # Technical model name used in XML (e.g. res_model="library.book").
    # Convention: module_prefix.model_name in lowercase with dots.
    _name = 'library.book'

    # Label shown in the UI (menus, breadcrumbs, chatter, etc.).
    _description = 'Library Book'

    # Default ordering when listing records (newest/name first is common).
    _order = 'book_name'

    # Char: short text field for the book title.
    book_name = fields.Char(
        string='Book Name',
        required=True,
        help='Title of the book',
    )

    # Char: author name.
    author = fields.Char(
        string='Author',
        help='Name of the author',
    )

    # Char: International Standard Book Number.
    isbn = fields.Char(
        string='ISBN',
        help='International Standard Book Number',
    )

    # Boolean: whether the book is currently issued to someone.
    # Default False means "available" when a new book is created.
    is_issued = fields.Boolean(
        string='Is Issued',
        default=False,
        help='Check if the book is currently issued/borrowed',
    )

    # Char: city name typed by the user.
    city = fields.Char(
        string='City',
        help='City name entered by the user',
    )

    # Char: weather result shown later; readonly so users cannot edit it.
    weather_info = fields.Char(
        string='Weather Info',
        readonly=True,
        help='Weather information filled later by the system',
    )

    def action_get_weather(self):
        """Fetch weather for the city from OpenWeatherMap and store it."""
        # Placeholder API key — replace with your real OpenWeatherMap key later.
        API_KEY = 'eaa1d720d71b926da0141d24db1998e6'

        for record in self:
            # Step 1: Stop if the user did not type a city name.
            if not record.city:
                raise UserError('Please enter a city name')

            # Step 2: Build the OpenWeatherMap URL (metric = Celsius).
            url = (
                'http://api.openweathermap.org/data/2.5/weather'
                f'?q={record.city}&appid={API_KEY}&units=metric'
            )

            try:
                # Step 3: Send the GET request and read the JSON reply.
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                data = response.json()

                # Step 4: Pull temperature and description from the JSON.
                temperature = data['main']['temp']
                description = data['weather'][0]['description']

                # Step 5: Save a short readable string into weather_info.
                record.weather_info = f'{temperature}°C, {description}'

            except requests.exceptions.RequestException as exc:
                # Step 6: If the network/API call fails, show a clear error.
                raise UserError(
                    f'Could not fetch weather for "{record.city}". '
                    f'Please check the city name, API key, and your internet connection.\n\n'
                    f'Details: {exc}'
                ) from exc
