# Deploy rapido su Render (HelPI Admin – FINALE)
1) Collega questa cartella come Blueprint (file `render.yaml` incluso) o fai push su Git.
2) In Render aggiungi le variabili (se non leggi da `.env.production` in una tua pipeline).
3) Apri la Shell e crea l'utente admin: `python manage.py createsuperuser`.
4) Aggiungi `api.helpi.it` come dominio e crea il CNAME nei DNS.
