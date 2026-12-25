# Bioverse Nexus

Bioverse Nexus is a Django-based educational platform for exploring, combining, and evaluating fictional organisms. It includes role-based accounts, a species dataset, hybrid organism generation, and optional AI-generated descriptions and images.

## Features

- Role-based user registration for scientists, governance members, and players
- Species dataset browsing and hybrid organism simulation
- Combined traits, benefits, and risk summaries
- AI-generated hybrid details through OpenRouter
- AI-generated hybrid artwork through Magic Hour
- Django admin interface for project data

## Tech Stack

- Python 3.11+
- Django 5.1
- SQLite
- Pandas
- OpenAI Python SDK
- Magic Hour SDK
- Pillow

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Waada-arch/bio_verse.git
cd bio_verse
```

### 2. Create and activate a virtual environment

**Windows:**

```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`, then add your own credentials:

```dotenv
DJANGO_SECRET_KEY=replace-with-a-long-random-secret
DJANGO_DEBUG=True
OPENROUTER_KEY=your-openrouter-api-key
MAGIC_HOUR_API_KEY=your-magic-hour-api-key
```

The application can start without API keys, but AI-generated text and images require valid credentials.

### 5. Prepare the database

```bash
cd bio
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

## Environment Variables

| Variable | Required | Purpose |
|---|---:|---|
| `DJANGO_SECRET_KEY` | Production | Django cryptographic secret |
| `DJANGO_DEBUG` | No | Set `True` for development |
| `OPENROUTER_KEY` | AI text | OpenRouter API credential |
| `MAGIC_HOUR_API_KEY` | AI images | Magic Hour API credential |

Never commit real API keys or `.env` files.

## Project Structure

```text
bio_verse/
├── bio/
│   ├── app/
│   │   ├── data/
│   │   ├── static/
│   │   ├── templates/
│   │   ├── models.py
│   │   └── views.py
│   ├── bio/
│   │   └── settings.py
│   └── manage.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Routes

| Route | Purpose |
|---|---|
| `/` | Login |
| `/register/` | Account registration |
| `/index/` | Species and hybrid interface |
| `/combine/` | Generate an organism combination |
| `/admin/` | Django administration |

## Development Checks

```bash
cd bio
python manage.py check
python manage.py test
```

## Deploy to Railway

The repository includes a production Django start command and static file configuration:

```bash
npx @railway/cli init --name bio-verse
npx @railway/cli up
```

Configure `DJANGO_SECRET_KEY`, `OPENROUTER_KEY`, and `MAGIC_HOUR_API_KEY` in the Railway service environment. Attach a PostgreSQL database for persistent application data.

## Security

- Keep API credentials in environment variables.
- Use a unique Django secret in deployed environments.
- Set `DJANGO_DEBUG=False` outside local development.
- Rotate any credential that has previously been committed to Git.

## Contributing

Contributions are welcome. Please open an issue describing a bug or proposed feature before submitting a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
