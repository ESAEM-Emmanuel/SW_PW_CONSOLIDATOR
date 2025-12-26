import pandas as pd
import numpy as np

# Créer les colonnes attendues
columns_expected = [
    'Date-pesée 1',
    'Heure-pesée 1', 
    'N° immatriculation',
    'Remorque',
    'Pont de la pesée 1',
    'Pont de la pesée 2',
    'Produit',
    'Poids 2',
    'Poids 1',
    'Poids net',
    'Tier',
    'Chargeur',
    'Transporteur',
    'Origine/Navire',
    'Destination',
    'Paiement',
    'Conteneur',
    'Plomb',
    'TYPE CONTENEUR',
    'ACTIVITE',
    'Chauffeur',
    'N° Bon de livraison',
    'N° COLIS',
    'Code de pesée',
    'Pont de la pesée 1',
    'Remorque',
    'Date-pesée 2',
    'Heure-pesée 2',
    'Opérateur 1',
    'Opérateur 2'
]

# Créer des données d'exemple
data = {
    'Date-pesée 1': ['2024-01-15', '2024-01-16', '2024-01-17'],
    'Heure-pesée 1': ['08:30:00', '09:15:00', '10:45:00'],
    'N° immatriculation': ['AB-123-CD', 'EF-456-GH', 'IJ-789-KL'],
    'Remorque': ['R1234', 'R5678', 'R9101'],
    'Pont de la pesée 1': ['Pont Nord', 'Pont Sud', 'Pont Est'],
    'Pont de la pesée 2': ['Pont Sud', 'Pont Nord', 'Pont Ouest'],
    'Produit': ['Ciment', 'Sable', 'Gravier'],
    'Poids 2': [25000, 18000, 22000],
    'Poids 1': [15000, 10000, 12000],
    'Poids net': [10000, 8000, 10000],
    'Tier': ['Tier 1', 'Tier 2', 'Tier 1'],
    'Chargeur': ['CEMEX', 'Lafarge', 'Vicat'],
    'Transporteur': ['Transports Dupont', 'Logistique Martin', 'Transport SA'],
    'Origine/Navire': ['Port du Havre', 'Port de Rouen', 'Port de Nantes'],
    'Destination': ['Chantier Paris', 'Chantier Lyon', 'Chantier Marseille'],
    'Paiement': ['Payé', 'En attente', 'Payé'],
    'Conteneur': ['CONT123456', 'CONT789012', 'CONT345678'],
    'Plomb': ['PL123', 'PL456', 'PL789'],
    'TYPE CONTENEUR': ['20 pieds', '40 pieds', '20 pieds'],
    'ACTIVITE': ['Chargement', 'Déchargement', 'Chargement'],
    'Chauffeur': ['DUPONT Jean', 'MARTIN Pierre', 'DURAND Paul'],
    'N° Bon de livraison': ['BL2024-001', 'BL2024-002', 'BL2024-003'],
    'N° COLIS': ['COLIS001', 'COLIS002', 'COLIS003'],
    'Code de pesée': ['PESEE001', 'PESEE002', 'PESEE003'],
    'Pont de la pesée 1': ['Pont Nord', 'Pont Sud', 'Pont Est'],
    'Remorque': ['R1234', 'R5678', 'R9101'],
    'Date-pesée 2': ['2024-01-15', '2024-01-16', '2024-01-17'],
    'Heure-pesée 2': ['16:30:00', '17:15:00', '18:45:00'],
    'Opérateur 1': ['OPER001', 'OPER002', 'OPER003'],
    'Opérateur 2': ['OPER011', 'OPER012', 'OPER013']
}

# Créer le DataFrame
df_template = pd.DataFrame(data, columns=columns_expected)

# Enregistrer le template
df_template.to_excel('Template_SW_Test.xlsx', index=False)

print("Template créé avec succès : 'Template_SW_Test.xlsx'")
print(f"Nombre de colonnes : {len(columns_expected)}")
print(f"Nombre de lignes : {len(df_template)}")