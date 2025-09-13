# Im Notebook oder Python-Skript ausführen
import kagglehub
import shutil

# Datensatz downloaden
path = kagglehub.dataset_download("suraj520/customer-support-ticket-dataset")
print("Heruntergeladen unter:", path)

# Optional: dauerhaft in data/ verschieben
shutil.move(path, "../data/customer_support_tickets.csv")
print("CSV nun gespeichert unter: ../data/customer_support_tickets.csv")
