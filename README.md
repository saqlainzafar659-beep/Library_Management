# Library Management

An Odoo 17 application module for managing a simple library catalogue. Track books by title, author, ISBN, and issue status, and optionally look up weather for a city via OpenWeatherMap.

## Features

- Create, edit, and list library books
- Store book name, author, ISBN, and issued/available status
- Enter a city and fetch live weather (temperature and description)
- Dedicated **Library Management** app menu with a Books list and form views
- Access rights for internal users (read, write, create, delete)

## Requirements

- [Odoo 17](https://www.odoo.com/)
- Python package: `requests` (for the weather API call)
- An [OpenWeatherMap](https://openweathermap.org/api) API key (for the Get Weather button)

## Module structure

```
library_management/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── library.py          # library.book model
├── views/
│   └── library_views.xml   # list, form, action, menus
└── security/
    └── ir.model.access.csv # access rules
```

## Installation

1. Copy the `library_management` folder into your Odoo addons path.
2. Install the `requests` library in the Odoo Python environment if it is not already available:

   ```bash
   pip install requests
   ```

3. Update the apps list in Odoo, then install **Library Management**.
4. Open **Library Management → Books** to start adding titles.

## Configuration

Replace the placeholder OpenWeatherMap API key in `library_management/models/library.py` (`API_KEY` inside `action_get_weather`) with your own key before using the weather feature in production.

## Usage

1. Go to **Library Management → Books**.
2. Create a book and fill in name, author, ISBN, and whether it is issued.
3. Optionally enter a **City**, then click **Get Weather** on the form to fill **Weather Info**.

## Model: `library.book`

| Field          | Type    | Description                          |
|----------------|---------|--------------------------------------|
| `book_name`    | Char    | Book title (required)                |
| `author`       | Char    | Author name                          |
| `isbn`         | Char    | ISBN                                 |
| `is_issued`    | Boolean | Whether the book is currently issued |
| `city`         | Char    | City used for weather lookup         |
| `weather_info` | Char    | Read-only weather result             |

## License

LGPL-3
