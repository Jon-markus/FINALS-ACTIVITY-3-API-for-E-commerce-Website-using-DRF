# E-commerce Products API (Django REST Framework)

A small REST API that serves an online store's products and categories.
Includes 25 seeded products across 6 categories.

## Endpoints

| Method | URL | What it does |
|---|---|---|
| GET | `/api/` | API root (browsable) |
| GET | `/api/products/` | List products (10 per page) |
| GET | `/api/products/<id>/` | One product |
| POST | `/api/products/` | Create a product (login required) |
| PUT/PATCH | `/api/products/<id>/` | Update a product (login required) |
| DELETE | `/api/products/<id>/` | Delete a product (login required) |
| GET | `/api/categories/` | List categories |

Useful query parameters on `/api/products/`:

- `?search=keyboard` – searches name, brand, description, category
- `?category=2` or `?category_slug=books`
- `?min_price=500&max_price=2000`
- `?available=true`
- `?ordering=price` or `?ordering=-rating`
- `?page=2`

Admin site: `/admin/`  ·  Login button for the browsable API: `/api-auth/login/`

---

## Run it locally

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py makemigrations products
python manage.py migrate
python manage.py seed_products    # loads the 25 sample products
python manage.py createsuperuser  # for /admin and for POST/PUT/DELETE
python manage.py test             # optional: runs the 8 included tests
python manage.py runserver
```

Open these in your browser:

- http://127.0.0.1:8000/api/
- http://127.0.0.1:8000/api/products/
- http://127.0.0.1:8000/api/products/?search=air&ordering=price

---

## Deploy to PythonAnywhere

1. **Upload the code.** Zip this folder, then on the PythonAnywhere **Files** tab
   upload it to your home directory and unzip it (or `git clone` your repo from a
   Bash console). You should end up with `~/ecommerce_api/manage.py`.

2. **Create a virtualenv and install.** Open a **Bash console**:
   ```bash
   cd ~/ecommerce_api
   mkvirtualenv --python=/usr/bin/python3.12 ecomenv   # use a version your account offers
   pip install -r requirements.txt
   ```

3. **Set up the database.**
   ```bash
   python manage.py makemigrations products
   python manage.py migrate
   python manage.py seed_products
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```

4. **Create the web app.** **Web** tab → *Add a new web app* → *Manual
   configuration* → pick the same Python version you used for the virtualenv.

5. **Configure the Web tab:**
   - **Source code:** `/home/YOURUSERNAME/ecommerce_api`
   - **Virtualenv:** `/home/YOURUSERNAME/.virtualenvs/ecomenv`
   - **Static files:** URL `/static/` → Directory `/home/YOURUSERNAME/ecommerce_api/staticfiles`
   - **WSGI configuration file:** click the link, delete everything, and paste:
     ```python
     import os
     import sys

     path = "/home/YOURUSERNAME/ecommerce_api"
     if path not in sys.path:
         sys.path.insert(0, path)

     os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"

     from django.core.wsgi import get_wsgi_application
     application = get_wsgi_application()
     ```

6. Click the green **Reload** button, then visit
   `https://YOURUSERNAME.pythonanywhere.com/api/products/`.

`ALLOWED_HOSTS` already allows `*.pythonanywhere.com`. Once it works, you can set
`DJANGO_DEBUG=0` (Web tab → *Environment variables*, or in the WSGI file) and set
your own `DJANGO_SECRET_KEY`.

### Troubleshooting
- **500 / "Something went wrong":** check the **Error log** link on the Web tab.
- **`no such table`:** you skipped `makemigrations` / `migrate` in the same virtualenv.
- **Empty list:** run `python manage.py seed_products`.
- **No styling on the browsable API:** run `collectstatic` and check the Static files mapping.
