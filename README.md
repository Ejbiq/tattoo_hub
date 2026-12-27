# Tattoo Hub 

Django web app for tattoo artists and people who want to start tattooing.

## Features

- Product search REST API
- Product import from Kwadron, Dziaraj, Barber DTS and Celtic Supply
- Custom user model with roles

## Setup (Windows)

```powershell
py -m venv tattoo_venv
tattoo_venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env   # then set SECRET_KEY and DEBUG=True
python manage.py migrate
python manage.py runserver
```

## Import products

```powershell
python manage.py import_shop kwadron --skip-existing
Same with other shops
```

Available shops: `kwadron`, `dziaraj`, `barberdts`, `celtic`.

## Search

`GET /api/products/?q=ink&max_price=100&shop=Kwadron`

## Tests

```powershell
python manage.py test
```