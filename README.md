# Keyhunter

AI project Practise befor PFE

# Commande to setup env

python3 -m venv venv
pip install -r requirements.txt

# Commande to run app

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

API: http://localhost:8000
Documentation automatique: http://localhost:8000/docs
Documentation alternative: http://localhost:8000/redoc
