# Omnie

Strona informacyjna o mnie jako o programiście. Projekt w Django.

## Uruchomienie

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Strona: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Podstrony

- `/` — start
- `/o-mnie/` — o mnie
- `/projekty/` — projekty
- `/kontakt/` — kontakt

Zdjęcie profilowe: `strona/static/strona/img/portret.jpg`  
Treść strony: `strona/views.py`
