# 📊 Open Data Bay Customer Support Analysis

## 🔍 Projektziel

Ziel dieses Projekts war es, die Frage zu beantworten:

**„Wie wirkt sich die First Response Time auf die Kundenzufriedenheit aus?“**

Das Projekt orientiert sich an der John Rollins Methodologie für Data Mining und folgt den klassischen Schritten:

- Problemdefinition – Kernfrage formuliert

- Datenanforderung & -sammlung – Datensatz über Kaggle geladen

- Datenaufbereitung – Cleaning, Typanpassungen, Feature Engineering

- Analyse & Modellierung – Regression zur Untersuchung des Zusammenhangs

- Interpretation & Fazit

## 🗂️ Datensatz

Quelle: [Kaggle Customer Support Dataset](https://www.kaggle.com/datasets/suraj520/customer-support-ticket-dataset?utm_source=chatgpt.com)

Umfang nach Cleaning: 2.769 Zeilen, 17 Spalten

Wichtige Features:

First Response Time

Customer Satisfaction Rating

Ticket Priority, Ticket Channel, Ticket Type

⚠️ Hinweis zu Datenlücken:
Der Datensatz enthielt keine direkte Metrik für „echte“ Response Times. Stattdessen wurde eine simulierte Variable First Response Time (Minuten) generiert (5 bis 1440 Minuten). Ergebnisse sind daher nicht repräsentativ für echte Supportdaten, sondern demonstrieren die Methodik.

## Features

- First Response Time  
- Customer Satisfaction Rating  
- Ticket Priority  
- Ticket Channel  
- Ticket Type

## Struktur

```
├── notebooks/                # Jupyter Notebooks
│   └── analysis.ipynb
├── scripts/                  # Python-Skripte (Daten-Download etc.)
│   └── download_dataset.py
├── output/                  # Visuals & Ergebnisse
│   ├── first_response_regression.png
│   └── regression_summary.txt
├── requirements.txt          # Abhängigkeiten
└── README.md                 # Projektdokumentation
```

## Lizenz

Dieses Repository enthält:

- **Eigenen Code & Notebooks:** MIT License  
- **Datensatz:** Kaggle Customer Support Dataset, CC0 (Public Domain), frei nutzbar  
  [Link zum Datensatz](https://www.kaggle.com/datasets/suraj520/customer-support-ticket-dataset)

