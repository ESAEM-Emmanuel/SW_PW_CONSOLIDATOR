# from PyQt5 import QtWidgets
# from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QWidget, QVBoxLayout, QProgressBar, QTextEdit, QGroupBox, QMessageBox, QSpacerItem, QSizePolicy
# from PyQt5.QtCore import Qt
# import sys
# import os
# import pandas as pd
# import slugify
# import time
# from sys import platform
# import subprocess

# def is_duplicates(item, list_):
#     """
#     Vérifie si un item est en double dans une liste après slugification
    
#     Args:
#         item: L'élément à vérifier
#         list_: La liste dans laquelle chercher les doublons
    
#     Returns:
#         bool: True si l'item est en double, False sinon
#     """
#     # Convertir tous les éléments de la liste en slugs (minuscules, sans accents)
#     list_ = [slugify.slugify(i) for i in list_]
    
#     # Trouver tous les éléments qui correspondent à l'item slugifié
#     indexes = [i for i in list_ if slugify.slugify(item) == i]
    
#     # Retourner True s'il y a plus d'une occurrence
#     return len(indexes) > 1


# class UI(QMainWindow):
#     def __init__(self):
#         super(UI, self).__init__()

#         # ============================================
#         # CONFIGURATION DE LA FENÊTRE PRINCIPALE
#         # ============================================
        
#         # Définir le titre de la fenêtre
#         self.setWindowTitle("SW to PW Consolidator")
        
#         # Définir la position et la taille de la fenêtre (x, y, largeur, hauteur)
#         self.setGeometry(100, 100, 800, 600)
        
#         # Définir la taille minimale de la fenêtre
#         self.setMinimumSize(600, 400)
        
#         # Appliquer un style CSS à la fenêtre principale
#         self.setStyleSheet("""
#             QMainWindow {
#                 background-color: #f5f5f5;
#                 font-family: 'Segoe UI', Arial, sans-serif;
#             }
#         """)
        
#         # ============================================
#         # CRÉATION DU WIDGET CENTRAL ET DU LAYOUT
#         # ============================================
        
#         # Créer un widget central qui contiendra tous les autres widgets
#         central_widget = QWidget()
#         self.setCentralWidget(central_widget)
        
#         # Créer un layout vertical principal
#         self.verticalLayout = QVBoxLayout()
        
#         # Définir l'espacement entre les widgets
#         self.verticalLayout.setSpacing(20)
        
#         # Définir les marges (haut, droite, bas, gauche)
#         self.verticalLayout.setContentsMargins(40, 40, 40, 40)
        
#         # Appliquer le layout au widget central
#         central_widget.setLayout(self.verticalLayout)
        
#         # ============================================
#         # TITRE ET DESCRIPTION DE L'APPLICATION
#         # ============================================
        
#         # Créer et configurer le label du titre
#         self.label_title = QLabel("SW to PW Consolidator")
#         self.label_title.setAlignment(Qt.AlignCenter)
#         self.label_title.setStyleSheet("""
#             QLabel {
#                 font-size: 28px;
#                 font-weight: bold;
#                 color: #2c3e50;
#                 padding: 10px;
#                 border-bottom: 2px solid #3498db;
#             }
#         """)
#         self.verticalLayout.addWidget(self.label_title)
        
#         # Créer et configurer le label de description
#         self.label_description = QLabel("Outil de consolidation des fichiers SW vers le format PW")
#         self.label_description.setAlignment(Qt.AlignCenter)
#         self.label_description.setStyleSheet("""
#             QLabel {
#                 font-size: 14px;
#                 color: #7f8c8d;
#                 padding-bottom: 20px;
#             }
#         """)
#         self.verticalLayout.addWidget(self.label_description)
        
#         # ============================================
#         # GROUPE POUR LA BARRE DE PROGRESSION
#         # ============================================
        
#         # Créer un groupe pour organiser les éléments de progression
#         self.groupBox_progress = QGroupBox("Progression")
#         self.groupBox_progress.setAlignment(Qt.AlignCenter)
        
#         # Créer un layout vertical pour le groupe de progression
#         layout_progress = QVBoxLayout()
#         layout_progress.setSpacing(10)
        
#         # Créer et configurer la barre de progression
#         self.progressBar = QProgressBar()
#         self.progressBar.setValue(0)  # Valeur initiale à 0%
#         self.progressBar.setAlignment(Qt.AlignCenter)  # Centrer le texte
#         self.progressBar.setTextVisible(True)  # Afficher le texte
#         self.progressBar.setFormat("%p%")  # Format: pourcentage
#         self.progressBar.setStyleSheet("""
#             QProgressBar {
#                 border: 2px solid #bdc3c7;
#                 border-radius: 5px;
#                 text-align: center;
#                 height: 25px;
#             }
#             QProgressBar::chunk {
#                 background-color: #3498db;
#                 border-radius: 3px;
#             }
#         """)
#         layout_progress.addWidget(self.progressBar)
        
#         # Créer et configurer le label du pourcentage
#         self.label_percentage = QLabel("0%")
#         self.label_percentage.setAlignment(Qt.AlignCenter)
#         self.label_percentage.setStyleSheet("""
#             QLabel {
#                 font-size: 18px;
#                 font-weight: bold;
#                 color: #2c3e50;
#             }
#         """)
#         layout_progress.addWidget(self.label_percentage)
        
#         # Appliquer le layout au groupe de progression
#         self.groupBox_progress.setLayout(layout_progress)
#         self.verticalLayout.addWidget(self.groupBox_progress)
        
#         # ============================================
#         # BOUTON PRINCIPAL DE SÉLECTION DE FICHIER
#         # ============================================
        
#         # Créer et configurer le bouton principal
#         self.pushButton = QPushButton("📁 Sélectionner un fichier SW")
#         self.pushButton.setMinimumHeight(60)  # Hauteur minimale
#         self.pushButton.setStyleSheet("""
#             QPushButton {
#                 background-color: #27ae60;
#                 color: white;
#                 border-radius: 8px;
#                 padding: 15px;
#                 border: none;
#                 font-size: 16px;
#                 font-weight: bold;
#             }
#             QPushButton:hover {
#                 background-color: #219653;
#             }
#             QPushButton:pressed {
#                 background-color: #1e874b;
#             }
#             QPushButton:disabled {
#                 background-color: #95a5a6;
#             }
#         """)
#         self.verticalLayout.addWidget(self.pushButton)
        
#         # ============================================
#         # GROUPE POUR LES MESSAGES DE STATUT
#         # ============================================
        
#         # Créer un groupe pour les messages de statut
#         self.groupBox_status = QGroupBox("Statut et Messages")
#         layout_status = QVBoxLayout()
        
#         # Créer et configurer la zone de texte pour les messages
#         self.textEdit_status = QTextEdit()
#         self.textEdit_status.setReadOnly(True)  # Zone en lecture seule
#         self.textEdit_status.setStyleSheet("""
#             QTextEdit {
#                 background-color: white;
#                 border: 1px solid #ddd;
#                 border-radius: 5px;
#                 padding: 10px;
#                 font-family: 'Consolas', 'Monaco', monospace;
#                 font-size: 12px;
#             }
#         """)
#         layout_status.addWidget(self.textEdit_status)
        
#         # Créer et configurer le label d'icône de statut
#         self.label_status_icon = QLabel("⚪ Prêt")
#         self.label_status_icon.setStyleSheet("""
#             QLabel {
#                 font-size: 13px;
#                 font-weight: bold;
#                 padding: 5px;
#             }
#         """)
#         layout_status.addWidget(self.label_status_icon)
        
#         self.groupBox_status.setLayout(layout_status)
#         self.verticalLayout.addWidget(self.groupBox_status)
        
#         # ============================================
#         # GROUPE POUR LES INFORMATIONS DU FICHIER
#         # ============================================
        
#         # Créer un groupe pour les informations du fichier (masqué par défaut)
#         self.groupBox_fileinfo = QGroupBox("Informations du fichier")
#         self.groupBox_fileinfo.setVisible(False)
#         layout_fileinfo = QVBoxLayout()
        
#         # Créer et configurer le label pour le nom du fichier
#         self.label_filename = QLabel("Fichier: Aucun fichier sélectionné")
#         self.label_filename.setStyleSheet("""
#             QLabel {
#                 padding: 5px;
#                 color: #2c3e50;
#             }
#         """)
#         layout_fileinfo.addWidget(self.label_filename)
        
#         # Créer et configurer le label pour la taille du fichier
#         self.label_filesize = QLabel("Taille: -")
#         self.label_filesize.setStyleSheet("""
#             QLabel {
#                 padding: 5px;
#                 color: #2c3e50;
#             }
#         """)
#         layout_fileinfo.addWidget(self.label_filesize)
        
#         self.groupBox_fileinfo.setLayout(layout_fileinfo)
#         self.verticalLayout.addWidget(self.groupBox_fileinfo)
        
#         # ============================================
#         # BOUTON POUR OUVRIR LE DOSSIER DE SORTIE
#         # ============================================
        
#         # Créer et configurer le bouton pour ouvrir le dossier (masqué par défaut)
#         self.pushButton_openfolder = QPushButton("📂 Ouvrir le dossier de sortie")
#         self.pushButton_openfolder.setVisible(False)
#         self.pushButton_openfolder.setStyleSheet("""
#             QPushButton {
#                 background-color: #3498db;
#                 color: white;
#                 border-radius: 5px;
#                 padding: 10px;
#             }
#             QPushButton:hover {
#                 background-color: #2980b9;
#             }
#         """)
#         self.verticalLayout.addWidget(self.pushButton_openfolder)
        
#         # Ajouter un espace flexible pour pousser les éléments vers le haut
#         self.verticalLayout.addStretch()
        
#         # ============================================
#         # BARRE DE MENU
#         # ============================================
        
#         # Créer la barre de menu
#         menubar = self.menuBar()
        
#         # Créer le menu "Fichier"
#         self.menuFichier = menubar.addMenu("Fichier")
#         self.actionQuitter = QtWidgets.QAction("Quitter", self)
#         self.actionQuitter.setShortcut("Ctrl+Q")  # Raccourci clavier
#         self.menuFichier.addAction(self.actionQuitter)
        
#         # Créer le menu "Aide"
#         self.menuAide = menubar.addMenu("Aide")
#         self.actionA_propos = QtWidgets.QAction("À propos", self)
#         self.menuAide.addAction(self.actionA_propos)
        
#         # ============================================
#         # BARRE D'ÉTAT
#         # ============================================
        
#         # Créer et configurer la barre d'état
#         self.statusbar = self.statusBar()
#         self.statusbar.setStyleSheet("""
#             QStatusBar {
#                 background-color: #ecf0f1;
#                 color: #2c3e50;
#                 font-size: 11px;
#             }
#         """)
        
#         # ============================================
#         # VARIABLES GLOBALES DE L'APPLICATION
#         # ============================================
        
#         # Chemin du dossier de sortie
#         self.output_path = ""
        
#         # Fichier actuellement sélectionné
#         self.current_file = ""
        
#         # ============================================
#         # CONNEXION DES SIGNAUX AUX SLOTS
#         # ============================================
        
#         # Connecter le clic du bouton principal à la fonction clicker
#         self.pushButton.clicked.connect(self.clicker)
        
#         # Connecter le clic du bouton "Ouvrir dossier" à la fonction correspondante
#         self.pushButton_openfolder.clicked.connect(self.open_output_folder)
        
#         # Connecter l'action "Quitter" à la fermeture de l'application
#         self.actionQuitter.triggered.connect(self.close)
        
#         # Connecter l'action "À propos" à la fonction correspondante
#         self.actionA_propos.triggered.connect(self.show_about)
        
#         # Initialiser l'interface utilisateur
#         self.reset_ui()
        
#         # Afficher la fenêtre
#         self.show()
    
#     def reset_ui(self):
#         """
#         Réinitialise l'interface utilisateur à l'état initial
#         """
#         # Réinitialiser la barre de progression
#         self.progressBar.setValue(0)
#         self.label_percentage.setText("0%")
        
#         # Réinitialiser le statut
#         self.label_status_icon.setText("⚪ Prêt")
#         self.label_status_icon.setStyleSheet("color: #7f8c8d;")
        
#         # Effacer et réinitialiser les messages
#         self.textEdit_status.clear()
#         self.textEdit_status.append(f"🕒 {time.strftime('%d/%m/%Y %H:%M:%S')} - Application démarrée")
#         self.textEdit_status.append("📋 Prêt à traiter un fichier SW")
        
#         # Masquer les groupes d'information
#         self.groupBox_fileinfo.setVisible(False)
#         self.pushButton_openfolder.setVisible(False)
        
#         # Réactiver le bouton principal
#         self.pushButton.setEnabled(True)
    
#     def update_progress(self, value, message=""):
#         """
#         Met à jour la barre de progression et affiche un message
        
#         Args:
#             value: Valeur de progression (0-100)
#             message: Message optionnel à afficher
#         """
#         # Mettre à jour la barre de progression
#         self.progressBar.setValue(value)
#         self.label_percentage.setText(f"{value}%")
        
#         # Ajouter le message si fourni
#         if message:
#             self.textEdit_status.append(message)
        
#         # Traiter les événements en attente pour mettre à jour l'interface
#         QApplication.processEvents()
    
#     def set_status(self, status, color="#7f8c8d"):
#         """
#         Met à jour le statut de l'application
        
#         Args:
#             status: Statut à afficher
#             color: Couleur du statut
#         """
#         # Dictionnaire des icônes de statut
#         status_icons = {
#             "ready": "⚪ Prêt",
#             "processing": "🟡 Traitement en cours",
#             "success": "🟢 Terminé avec succès",
#             "error": "🔴 Erreur",
#             "warning": "🟠 Avertissement"
#         }
        
#         # Définir le texte du statut
#         if status in status_icons:
#             self.label_status_icon.setText(status_icons[status])
#         else:
#             self.label_status_icon.setText(status)
        
#         # Définir la couleur du statut
#         self.label_status_icon.setStyleSheet(f"color: {color};")
        
#         # Traiter les événements en attente
#         QApplication.processEvents()
    
#     def format_file_size(self, size_bytes):
#         """
#         Formate la taille d'un fichier en unités lisibles
        
#         Args:
#             size_bytes: Taille en octets
        
#         Returns:
#             str: Taille formatée (ex: "1.23 MB")
#         """
#         # Unités de taille
#         units = ['B', 'KB', 'MB', 'GB']
        
#         # Convertir en unités appropriées
#         for unit in units:
#             if size_bytes < 1024.0:
#                 return f"{size_bytes:.2f} {unit}"
#             size_bytes /= 1024.0
        
#         # Si la taille est très grande, utiliser TB
#         return f"{size_bytes:.2f} TB"
    
#     def show_about(self):
#         """Affiche la boîte de dialogue À propos"""
#         about_text = """
#         <h3>SW to PW Consolidator</h3>
#         <p>Version 1.0.0</p>
#         <p>Outil de consolidation des fichiers SW vers le format PW</p>
#         <p>Développé avec PyQt5 et pandas</p>
#         <p>© 2025 - Tous droits réservés</p>
#         """
#         QMessageBox.about(self, "À propos", about_text)
    
#     def open_output_folder(self):
#         """Ouvre le dossier contenant le fichier généré"""
#         # Vérifier si le chemin de sortie existe
#         if self.output_path and os.path.exists(self.output_path):
#             try:
#                 # Ouvrir le dossier selon le système d'exploitation
#                 if platform == "win32":
#                     os.startfile(self.output_path)
#                 elif platform == "darwin":  # macOS
#                     subprocess.call(["open", self.output_path])
#                 else:  # Linux et autres
#                     subprocess.call(["xdg-open", self.output_path])
#             except Exception as e:
#                 self.textEdit_status.append(f"⚠ Impossible d'ouvrir le dossier: {str(e)}")
#         else:
#             self.textEdit_status.append("⚠ Aucun dossier de sortie disponible")
    
#     def clicker(self):
#         """
#         Gère le clic sur le bouton principal
#         Cette fonction est le cœur de l'application
#         """
#         # ============================================
#         # ÉTAPE 1: RÉINITIALISATION DE L'INTERFACE
#         # ============================================
        
#         # Réinitialiser l'interface
#         self.reset_ui()
        
#         # Définir le statut "Traitement en cours"
#         self.set_status("processing", "#f39c12")
        
#         # ============================================
#         # ÉTAPE 2: SÉLECTION DU FICHIER
#         # ============================================
        
#         # Afficher le message de sélection
#         self.update_progress(0, "📁 Sélection du fichier...")
        
#         # Définir les filtres pour la boîte de dialogue
#         filters = "Fichiers Excel (*.xls *.xlsx);;Tous les fichiers (*.*)"
        
#         # Ouvrir la boîte de dialogue de sélection de fichier
#         fname, _ = QFileDialog.getOpenFileName(
#             self, 
#             "Sélectionnez un fichier SW", 
#             "", 
#             filters
#         )
        
#         # Si aucun fichier n'est sélectionné, arrêter
#         if not fname:
#             self.update_progress(0, "❌ Aucun fichier sélectionné")
#             self.set_status("ready")
#             return
        
#         # ============================================
#         # ÉTAPE 3: VÉRIFICATION DE L'EXTENSION
#         # ============================================
        
#         # Vérifier si le fichier a une extension Excel valide
#         if not str(fname).lower().split("/")[-1].endswith(('.xls', '.xlsx')):
#             self.update_progress(0, f"❌ Le fichier n'est pas un fichier Excel valide: {fname}")
#             self.set_status("error", "#e74c3c")
#             return
        
#         # ============================================
#         # ÉTAPE 4: AFFICHAGE DES INFORMATIONS DU FICHIER
#         # ============================================
        
#         # Enregistrer le fichier actuel
#         self.current_file = fname
        
#         # Obtenir la taille du fichier
#         file_size = os.path.getsize(fname)
        
#         # Mettre à jour les labels d'information
#         self.label_filename.setText(f"Fichier: {os.path.basename(fname)}")
#         self.label_filesize.setText(f"Taille: {self.format_file_size(file_size)}")
        
#         # Afficher le groupe d'information
#         self.groupBox_fileinfo.setVisible(True)
        
#         # Afficher le message de confirmation
#         self.update_progress(0, f"✅ Fichier sélectionné: {os.path.basename(fname)}")
        
#         try:
#             # ============================================
#             # ÉTAPE 5: DÉFINITION DES COLONNES
#             # ============================================
            
#             # Colonnes cibles (format PowerWeight)
#             pw_columns = ["Date heure1", "Véhicule", "Remorque", "Point Passage1 Designation", 
#                          "Point Passage2 Designation", "Produit designation", "Poids brut", 
#                          "Poids tare", "Poids net", "Tiers / Acconier designation", 
#                          "Chargeur designation", "Transporteur designation", "Navire / Origine designation", 
#                          "Destination designation", "Montant perçu designation", "Container", 
#                          "N° Plomb", "Reste à rembourser designation", "AutoEnlev / Embarq", 
#                          "N° Colis", "Poids1", "Type", "Activité", "Poids2", "Chauffeur", 
#                          "Chantier", "N° CAP", "Numero", "Numero1", "Point Passage1", 
#                          "Chargeur", "Reste à rembourser", "Transporteur", "Type chargeur", 
#                          "Chargeur  adresse1", "Type véhicule conteneur accepte", 
#                          "Chargeur adresse2", "Chargeur adresse3", "Chargeur code postal", 
#                          "Chargeur ville", "Chargeur pays", "Chargeur pays1", "Chargeur siret", 
#                          "Type destination", "Type destination designation", "Destination adresse1", 
#                          "Destination adresse2", "Destination adresse3", "Destination code postal", 
#                          "Destination ville", "Destination pays", "Destination siret", 
#                          "Remorque designation", "N° Plomb designation", "N° Colis designation", 
#                          "Chauffeur designation", "AutoEnlev / Embarq  designation", "Annulé", 
#                          "CAP designation", "N° FID", "Lecteur RFID1", "Lecteur RFID1 Designation", 
#                          "Lecture LAPI1", "Date heure2", "Utilisateur 1", "Utilisateur 2"]
            
#             # Colonnes sources (format SW) en version slug (sans accents, minuscules)
#             # NOTE IMPORTANTE: Les correspondances sont maintenant mieux définies
            
#             # =========== CORRESPONDANCE DES COLONNES - DÉBUT ===========
            
#             # Listes des colonnes sources SW avec leurs correspondances PW
#             # Les indices dans ces listes correspondent aux colonnes pw_columns
            
#             # Version slug (sans accents, minuscules)
#             sw_columns_slug = ['date-pesee-1', 'heure-pesee-1', 'ndeg-immatriculation', 'remorque', 
#                               'pont-de-la-pesee-1', 'pont-de-la-pesee-2', 'produit', 'poids-2', 
#                               'poids-1', 'poids-net', 'tier', 'chargeur', 'transporteur', 
#                               'origine-navire', 'destination', 'paiement', 'conteneur', 'plomb', 
#                               'type-conteneur', 0, 0, 0, 0, 'activite', 0, 'chauffeur', 
#                               'ndeg-bon-de-livraison', 'ndeg-colis', 'code-de-pesee', 0, 
#                               'pont-de-la-pesee-1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
#                               0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'remorque', 0, 0, 0, 
#                               0, 0, 0, 0, 0, 0, 0, 0, 'date-pesee-2', 'heure-pesee-2', 'operateur-1', 'operateur-2']
            
#             # Version originale (avec accents)
#             sw_columns = ['Date-pesée 1', 'Heure-pesée 1', 'N° immatriculation', 'Remorque', 
#                          'Pont de la pesée 1', 'Pont de la pesée 2', 'Produit', 'Poids 2', 
#                          'Poids 1', 'Poids net', 'Tier', 'Chargeur', 'Transporteur', 
#                          'Origine/Navire', 'Destination', 'Paiement', 'Conteneur', 'Plomb', 
#                          'TYPE CONTENEUR', 0, 0, 0, 0, 'ACTIVITE', 0, 'Chauffeur', 
#                          'N° Bon de livraison', 'N° COLIS', 'Code de pesée', 0, 
#                          'Pont de la pesée 1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
#                          0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'Remorque', 0, 0, 0, 
#                          0, 0, 0, 0, 0, 0, 0, 0, 'Date-pesée 2', 'Heure-pesée 2', 'Opérateur 1', 'Opérateur 2']
            
#             # =========== CORRESPONDANCE DES COLONNES - FIN ===========
            
#             # ============================================
#             # ÉTAPE 6: CHARGEMENT DU FICHIER EXCEL
#             # ============================================
            
#             # Afficher le message de chargement
#             self.update_progress(25, "📥 Chargement du fichier Excel...")
            
#             # Petit délai pour l'affichage
#             time.sleep(0.08)
            
#             # Forcer la mise à jour de l'interface
#             QApplication.processEvents()
            
#             # Charger le fichier Excel avec pandas
#             df_sw = pd.read_excel(fname)
            
#             # Afficher le message de confirmation
#             self.update_progress(50, "✅ Chargement du fichier terminé avec succès...")
            
#             # Petit délai pour l'affichage
#             time.sleep(0.04)
            
#             # Forcer la mise à jour de l'interface
#             QApplication.processEvents()
            
#             # ============================================
#             # ÉTAPE 7: VÉRIFICATION DES COLONNES
#             # ============================================
            
#             # Dictionnaire pour le mapping des colonnes
#             column_dict = dict()
            
#             # Liste des colonnes manquantes
#             missed_columns = []
            
#             # Vérifier chaque colonne attendue
#             for column in [sw for sw in sw_columns_slug if sw]:
#                 # Vérifier si la colonne existe dans le fichier (après slugification)
#                 if column not in [slugify.slugify(k) for k in df_sw.columns.tolist()]:
#                     # Ajouter la colonne manquante à la liste
#                     missed_columns.append(sw_columns[sw_columns_slug.index(column)])
            
#             # Créer le dictionnaire de mapping
#             for column in df_sw.columns:
#                 # Convertir le nom de la colonne en slug
#                 col_slug = slugify.slugify(str(column))
                
#                 # Si le slug est dans la liste des colonnes attendues, l'ajouter au mapping
#                 if col_slug in [k for k in sw_columns_slug if k]:
#                     column_dict[column] = col_slug
            
#             # Dictionnaire pour les données transformées
#             data = dict()
            
#             # Renommer les colonnes selon le mapping
#             df_sw = df_sw.rename(columns=column_dict)
            
#             # Remplacer les valeurs NaN par des chaînes vides
#             df_sw = df_sw.fillna('')
            
#             # ============================================
#             # ÉTAPE 8: VÉRIFICATION DES COLONNES MANQUANTES
#             # ============================================
            
#             if missed_columns:
#                 # Construire le message d'erreur
#                 error_msg = f"❌ Erreur!! Les libellés des colonnes possèdent des erreurs d'orthographe ou sont incomplètes\nVeuillez vérifier le fichier\n\nLes libellés des colonnes manquantes sont: \n"
#                 for col in missed_columns:
#                     error_msg += f"  - {col}\n"
                
#                 # Afficher le message d'erreur
#                 self.textEdit_status.append(error_msg)
                
#                 # Changer le style de la barre de progression en rouge
#                 self.progressBar.setStyleSheet("""
#                     QProgressBar {border: 2px solid red;} 
#                     QProgressBar::chunk {background-color: red;}
#                 """)
                
#                 # Définir le statut "Erreur"
#                 self.set_status("error", "#e74c3c")
#                 return
            
#             else:
#                 # ============================================
#                 # ÉTAPE 9: TRAITEMENT DES DONNÉES
#                 # ============================================
                
#                 # Afficher le message de traitement
#                 self.update_progress(60, "🔄 Traitement des données...")
                
#                 # Copier la liste des colonnes sources pour le traitement
#                 sw_columns_slug_temp = sw_columns_slug.copy()
                
#                 # Remplacer les zéros par des espaces
#                 sw_columns_slug_temp = [s if s else " " for s in sw_columns_slug_temp]
                
#                 # ============================================
#                 # ÉTAPE 10: MAPPING MANUEL DES COLONNES
#                 # ============================================
#                 # Créer le dictionnaire data en s'assurant de l'ordre des colonnes
#                 data = {}

#                 # 1. Colonnes spéciales qui nécessitent une combinaison
#                 self.textEdit_status.append(f"🔗 Mapping: 'Date heure1' ← 'date-pesee-1' + 'heure-pesee-1'")
#                 data["Date heure1"] = pd.Series([f"{p} {m}" for p, m in zip(
#                     df_sw["date-pesee-1"], df_sw["heure-pesee-1"]
#                 )])

#                 # 2. Mapping direct pour les colonnes PW dans l'ordre exact
#                 # Suivant l'ordre de pw_columns

#                 # Colonne 2: Véhicule
#                 self.textEdit_status.append(f"🔗 Mapping: 'Véhicule' ← 'ndeg-immatriculation'")
#                 data["Véhicule"] = df_sw["ndeg-immatriculation"]

#                 # Colonne 3: Remorque  
#                 self.textEdit_status.append(f"🔗 Mapping: 'Remorque' ← 'remorque'")
#                 data["Remorque"] = df_sw["remorque"]

#                 # Colonne 4: Point Passage1 Designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Point Passage1 Designation' ← 'pont-de-la-pesee-1'")
#                 data["Point Passage1 Designation"] = df_sw["pont-de-la-pesee-1"]

#                 # Colonne 5: Point Passage2 Designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Point Passage2 Designation' ← 'pont-de-la-pesee-2'")
#                 data["Point Passage2 Designation"] = df_sw["pont-de-la-pesee-2"]

#                 # Colonne 6: Produit designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Produit designation' ← 'produit'")
#                 data["Produit designation"] = df_sw["produit"]

#                 # Colonne 7: Poids brut
#                 self.textEdit_status.append(f"🔗 Mapping: 'Poids brut' ← 'poids-2'")
#                 data["Poids brut"] = df_sw["poids-2"]

#                 # Colonne 8: Poids tare
#                 self.textEdit_status.append(f"🔗 Mapping: 'Poids tare' ← 'poids-1'")
#                 data["Poids tare"] = df_sw["poids-1"]

#                 # Colonne 9: Poids net
#                 self.textEdit_status.append(f"🔗 Mapping: 'Poids net' ← 'poids-net'")
#                 data["Poids net"] = df_sw["poids-net"]

#                 # Colonne 10: Tiers / Acconier designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Tiers / Acconier designation' ← 'tier'")
#                 data["Tiers / Acconier designation"] = df_sw["tier"]

#                 # Colonne 11: Chargeur designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Chargeur designation' ← 'chargeur'")
#                 data["Chargeur designation"] = df_sw["chargeur"]

#                 # Colonne 12: Transporteur designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Transporteur designation' ← 'transporteur'")
#                 data["Transporteur designation"] = df_sw["transporteur"]

#                 # Colonne 13: Navire / Origine designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Navire / Origine designation' ← 'origine-navire'")
#                 data["Navire / Origine designation"] = df_sw["origine-navire"]

#                 # Colonne 14: Destination designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Destination designation' ← 'destination'")
#                 data["Destination designation"] = df_sw["destination"]

#                 # Colonne 15: Montant perçu designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Montant perçu designation' ← 'paiement'")
#                 data["Montant perçu designation"] = df_sw["paiement"]

#                 # Colonne 16: Container
#                 self.textEdit_status.append(f"🔗 Mapping: 'Container' ← 'conteneur'")
#                 data["Container"] = df_sw["conteneur"]

#                 # Colonne 17: N° Plomb
#                 self.textEdit_status.append(f"🔗 Mapping: 'N° Plomb' ← 'plomb'")
#                 data["N° Plomb"] = df_sw["plomb"]

#                 # Colonne 18: Reste à rembourser designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'Reste à rembourser designation' ← 'type-conteneur'")
#                 data["Reste à rembourser designation"] = df_sw["type-conteneur"]

#                 # Colonne 19: AutoEnlev / Embarq (vide)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'AutoEnlev / Embarq'")
#                 data["AutoEnlev / Embarq"] = pd.Series([""] * len(df_sw))

#                 # Colonne 20: N° Colis (vide)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'N° Colis'")
#                 data["N° Colis"] = pd.Series([""] * len(df_sw))

#                 # Colonne 21: Poids1 (vide - doublon de Poids tare)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'Poids1'")
#                 data["Poids1"] = pd.Series([""] * len(df_sw))

#                 # Colonne 22: Type (vide - doublon de type-conteneur)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'Type'")
#                 data["Type"] = pd.Series([""] * len(df_sw))

#                 # Colonne 23: Activité
#                 self.textEdit_status.append(f"🔗 Mapping: 'Activité' ← 'activite'")
#                 data["Activité"] = df_sw["activite"]

#                 # Colonne 24: Poids2 (vide - doublon de Poids brut)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'Poids2'")
#                 data["Poids2"] = pd.Series([""] * len(df_sw))

#                 # Colonne 25: Chauffeur
#                 self.textEdit_status.append(f"🔗 Mapping: 'Chauffeur' ← 'chauffeur'")
#                 data["Chauffeur"] = df_sw["chauffeur"]

#                 # Colonne 26: Chantier
#                 self.textEdit_status.append(f"🔗 Mapping: 'Chantier' ← 'ndeg-bon-de-livraison'")
#                 data["Chantier"] = df_sw["ndeg-bon-de-livraison"]

#                 # Colonne 27: N° CAP
#                 self.textEdit_status.append(f"🔗 Mapping: 'N° CAP' ← 'ndeg-colis'")
#                 data["N° CAP"] = df_sw["ndeg-colis"]

#                 # Colonne 28: Numero
#                 self.textEdit_status.append(f"🔗 Mapping: 'Numero' ← 'code-de-pesee'")
#                 data["Numero"] = df_sw["code-de-pesee"]

#                 # Colonne 29: Numero1 (vide)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'Numero1'")
#                 data["Numero1"] = pd.Series([""] * len(df_sw))

#                 # Colonne 30: Point Passage1
#                 self.textEdit_status.append(f"🔗 Mapping: 'Point Passage1' ← 'pont-de-la-pesee-1'")
#                 data["Point Passage1"] = df_sw["pont-de-la-pesee-1"]

#                 # Colonne 31: Chargeur (vide - doublon)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'Chargeur'")
#                 data["Chargeur"] = pd.Series([""] * len(df_sw))

#                 # Colonne 32: Reste à rembourser (vide - doublon)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'Reste à rembourser'")
#                 data["Reste à rembourser"] = pd.Series([""] * len(df_sw))

#                 # Colonne 33: Transporteur (vide - doublon)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'Transporteur'")
#                 data["Transporteur"] = pd.Series([""] * len(df_sw))

#                 # Colonnes 34-51: Toutes vides
#                 for col in ["Type chargeur", "Chargeur  adresse1", "Type véhicule conteneur accepte", 
#                             "Chargeur adresse2", "Chargeur adresse3", "Chargeur code postal", 
#                             "Chargeur ville", "Chargeur pays", "Chargeur pays1", "Chargeur siret", 
#                             "Type destination", "Type destination designation", "Destination adresse1", 
#                             "Destination adresse2", "Destination adresse3", "Destination code postal", 
#                             "Destination ville", "Destination pays", "Destination siret"]:
#                     self.textEdit_status.append(f"⚪ Colonne vide: '{col}'")
#                     data[col] = pd.Series([""] * len(df_sw))

#                 # Colonne 52: Remorque designation (doublon)
#                 self.textEdit_status.append(f"🔗 Mapping: 'Remorque designation' ← 'remorque'")
#                 data["Remorque designation"] = df_sw["remorque"]

#                 # Colonne 53: N° Plomb designation (doublon)
#                 self.textEdit_status.append(f"🔗 Mapping: 'N° Plomb designation' ← 'plomb'")
#                 data["N° Plomb designation"] = df_sw["plomb"]

#                 # Colonne 54: N° Colis designation (vide)
#                 self.textEdit_status.append(f"⚪ Colonne vide: 'N° Colis designation'")
#                 data["N° Colis designation"] = pd.Series([""] * len(df_sw))

#                 # Colonne 55: Chauffeur designation (doublon)
#                 self.textEdit_status.append(f"🔗 Mapping: 'Chauffeur designation' ← 'chauffeur'")
#                 data["Chauffeur designation"] = df_sw["chauffeur"]

#                 # Colonne 56: AutoEnlev / Embarq  designation
#                 self.textEdit_status.append(f"🔗 Mapping: 'AutoEnlev / Embarq  designation' ← 'remorque'")
#                 data["AutoEnlev / Embarq  designation"] = df_sw["remorque"]

#                 # Colonnes 57-63: Toutes vides
#                 for col in ["Annulé", "CAP designation", "N° FID", "Lecteur RFID1", 
#                             "Lecteur RFID1 Designation", "Lecture LAPI1"]:
#                     self.textEdit_status.append(f"⚪ Colonne vide: '{col}'")
#                     data[col] = pd.Series([""] * len(df_sw))

#                 # Colonne 64: Date heure2
#                 self.textEdit_status.append(f"🔗 Mapping: 'Date heure2' ← 'date-pesee-2' + 'heure-pesee-2'")
#                 data["Date heure2"] = pd.Series([f"{p} {m}" for p, m in zip(
#                     df_sw["date-pesee-2"], df_sw["heure-pesee-2"]
#                 )])

#                 # Colonne 65: Utilisateur 1
#                 self.textEdit_status.append(f"🔗 Mapping: 'Utilisateur 1' ← 'operateur-1'")
#                 data["Utilisateur 1"] = df_sw["operateur-1"]

#                 # Colonne 66: Utilisateur 2
#                 self.textEdit_status.append(f"🔗 Mapping: 'Utilisateur 2' ← 'operateur-2'")
#                 data["Utilisateur 2"] = df_sw["operateur-2"]
                
#                 # ============================================
#                 # ÉTAPE 11: FIN DU TRAITEMENT
#                 # ============================================
                
#                 # Afficher le message de confirmation
#                 self.update_progress(75, "✅ Traitement des données terminé")
                
#                 # Petit délai pour l'affichage
#                 time.sleep(0.05)
                
#                 # Forcer la mise à jour de l'interface
#                 QApplication.processEvents()
                
#                 # ============================================
#                 # ÉTAPE 12: CRÉATION DU DATAFRAME FINAL
#                 # ============================================
                
#                 # Créer le DataFrame à partir du dictionnaire
#                 dataframe = pd.DataFrame.from_dict(data)
                
#                 # Définir les noms des colonnes
#                 dataframe.columns = pw_columns
                
#                 # ============================================
#                 # ÉTAPE 13: GÉNÉRATION DU NOM DE FICHIER
#                 # ============================================
                
#                 # Afficher le message de génération
#                 self.update_progress(85, "💾 Génération du fichier Excel consolidé...")
                
#                 # ============================================
#                 # ÉTAPE 14: GESTION DES FICHIERS EXISTANTS
#                 # ============================================
                
#                 # Générer le nom de base du document
#                 if platform.lower().__contains__("win"):
#                     # Pour Windows, utiliser split('/')
#                     base_name = fname.split('/')[-1].split('.')[0].replace(" ", "_")
#                 else:
#                     # Pour les autres systèmes, utiliser os.path
#                     base_name = os.path.basename(fname).split('.')[0].replace(" ", "_")
                
#                 # Définir le préfixe du fichier de sortie
#                 prefix = "CONSOLIDE_"
                
#                 # Déterminer le répertoire de sortie
#                 output_dir = os.path.dirname(fname) or os.getcwd()
                
#                 # Nom de base du fichier de sortie
#                 base_output_filename = f"{prefix}{base_name}.xlsx"
                
#                 # Chemin complet initial
#                 output_path = os.path.join(output_dir, base_output_filename)
                
#                 # ============================================
#                 # ÉTAPE 15: VÉRIFICATION ET NUMÉROTATION
#                 # ============================================
                
#                 # Vérifier si le fichier existe déjà
#                 if os.path.exists(output_path):
#                     # Initialiser le compteur
#                     counter = 1
                    
#                     # Générer un nouveau nom avec numéro
#                     while True:
#                         # Créer le nouveau nom avec numéro
#                         new_filename = f"{prefix}{base_name}_{counter}.xlsx"
#                         new_output_path = os.path.join(output_dir, new_filename)
                        
#                         # Vérifier si ce nom est disponible
#                         if not os.path.exists(new_output_path):
#                             # Utiliser ce nom
#                             output_filename = new_filename
#                             output_path = new_output_path
#                             break
                        
#                         # Incrémenter le compteur
#                         counter += 1
#                 else:
#                     # Utiliser le nom de base
#                     output_filename = base_output_filename
                
#                 # ============================================
#                 # ÉTAPE 16: SAUVEGARDE DU FICHIER
#                 # ============================================
                
#                 # Sauvegarder le DataFrame en fichier Excel
#                 try:
#                     # Essayer d'enregistrer dans le répertoire courant
#                     dataframe.to_excel(output_path, index=False)
#                     self.output_path = os.path.dirname(os.path.abspath(output_path))
#                 except Exception as e:
#                     # Si échec, essayer dans le répertoire du fichier source
#                     output_dir = os.path.dirname(fname) or os.getcwd()
#                     output_path = os.path.join(output_dir, output_filename)
#                     dataframe.to_excel(output_path, index=False)
#                     self.output_path = output_dir
                
#                 # ============================================
#                 # ÉTAPE 17: FINALISATION
#                 # ============================================
                
#                 # Petit délai pour l'affichage
#                 time.sleep(0.06)
                
#                 # Forcer la mise à jour de l'interface
#                 QApplication.processEvents()
                
#                 # Afficher le message de fin
#                 self.update_progress(100, "✅ Fin de tâche...")
                
#                 # Définir le statut "Succès"
#                 self.set_status("success", "#27ae60")
                
#                 # ============================================
#                 # ÉTAPE 18: AFFICHAGE DES STATISTIQUES
#                 # ============================================
                
#                 # Afficher les statistiques du traitement
#                 self.textEdit_status.append(f"\n📈 Statistiques du traitement:")
#                 self.textEdit_status.append(f"   • Lignes traitées: {len(dataframe):,}")
#                 self.textEdit_status.append(f"   • Colonnes générées: {len(dataframe.columns)}")
#                 self.textEdit_status.append(f"   • Fichier généré: {output_filename}")
#                 self.textEdit_status.append(f"   • Emplacement: {os.path.abspath(output_path)}")
                
#                 # Ajouter un message si un fichier existant a été renommé
#                 if output_filename != base_output_filename:
#                     self.textEdit_status.append(f"   • Note: Le fichier a été renommé pour éviter l'écrasement")
                
#                 # Afficher un récapitulatif des nouvelles correspondances
#                 self.textEdit_status.append(f"\n🎯 Nouvelles correspondances ajoutées:")
#                 self.textEdit_status.append(f"   • 'Date heure2' ← 'date-pesee-2' + 'heure-pesee-2'")
#                 self.textEdit_status.append(f"   • 'Utilisateur 1' ← 'operateur-1'")
#                 self.textEdit_status.append(f"   • 'Utilisateur 2' ← 'operateur-2'")
                
#                 # ============================================
#                 # ÉTAPE 19: AFFICHAGE DU BOUTON "OUVRIR DOSSIER"
#                 # ============================================
                
#                 # Afficher le bouton pour ouvrir le dossier
#                 self.pushButton_openfolder.setVisible(True)
                
#         # ============================================
#         # GESTION DES EXCEPTIONS
#         # ============================================
        
#         except pd.errors.EmptyDataError:
#             # Fichier Excel vide
#             self.update_progress(0, "❌ Le fichier Excel est vide")
#             self.set_status("error", "#e74c3c")
            
#         except pd.errors.ParserError:
#             # Erreur de parsing du fichier Excel
#             self.update_progress(0, "❌ Erreur de parsing du fichier Excel")
#             self.set_status("error", "#e74c3c")
            
#         except PermissionError:
#             # Permission refusée pour écrire le fichier
#             self.update_progress(0, "❌ Permission refusée pour écrire le fichier")
#             self.set_status("error", "#e74c3c")
            
#         except Exception as e:
#             # Erreur inattendue
#             self.update_progress(0, f"❌ Erreur inattendue: {str(e)}")
            
#             # Afficher les colonnes attendues pour aider au débogage
#             self.textEdit_status.append(f"\nLes libellés des colonnes attendues sont:\n")
#             for i, col in enumerate(sw_columns, 1):
#                 if col != 0:  # Ne pas afficher les colonnes vides
#                     self.textEdit_status.append(f"  {i:2d}. {col}")
            
#             # Changer le style de la barre de progression en rouge
#             self.progressBar.setStyleSheet("""
#                 QProgressBar {border: 2px solid red;} 
#                 QProgressBar::chunk {background-color: red;}
#             """)
            
#             # Définir le statut "Erreur"
#             self.set_status("error", "#e74c3c")


# # ============================================
# # POINT D'ENTRÉE DE L'APPLICATION
# # ============================================

# if __name__ == "__main__":
#     # Initialiser l'application Qt
#     app = QApplication(sys.argv)
    
#     # Définir le style de l'application
#     app.setStyle("Fusion")
    
#     # Créer et afficher la fenêtre principale
#     UIWindow = UI()
    
#     # Démarrer la boucle d'événements de l'application
#     sys.exit(app.exec_())


from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QWidget, QVBoxLayout, QProgressBar, QTextEdit, QGroupBox, QMessageBox, QSpacerItem, QSizePolicy
from PyQt5.QtCore import Qt
import sys
import os
import pandas as pd
import slugify
import time
from sys import platform
import subprocess

def is_duplicates(item, list_):
    """
    Vérifie si un item est en double dans une liste après slugification
    
    Args:
        item: L'élément à vérifier
        list_: La liste dans laquelle chercher les doublons
    
    Returns:
        bool: True si l'item est en double, False sinon
    """
    # Convertir tous les éléments de la liste en slugs (minuscules, sans accents)
    list_ = [slugify.slugify(i) for i in list_]
    
    # Trouver tous les éléments qui correspondent à l'item slugifié
    indexes = [i for i in list_ if slugify.slugify(item) == i]
    
    # Retourner True s'il y a plus d'une occurrence
    return len(indexes) > 1


class UI(QMainWindow):
    def __init__(self):
        super(UI, self).__init__()

        # ============================================
        # CONFIGURATION DE LA FENÊTRE PRINCIPALE
        # ============================================
        
        # Définir le titre de la fenêtre
        self.setWindowTitle("SW to PW Consolidator")
        
        # Définir la position et la taille de la fenêtre (x, y, largeur, hauteur)
        self.setGeometry(100, 100, 800, 600)
        
        # Définir la taille minimale de la fenêtre
        self.setMinimumSize(600, 400)
        
        # Appliquer un style CSS à la fenêtre principale
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
        """)
        
        # ============================================
        # CRÉATION DU WIDGET CENTRAL ET DU LAYOUT
        # ============================================
        
        # Créer un widget central qui contiendra tous les autres widgets
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Créer un layout vertical principal
        self.verticalLayout = QVBoxLayout()
        
        # Définir l'espacement entre les widgets
        self.verticalLayout.setSpacing(20)
        
        # Définir les marges (haut, droite, bas, gauche)
        self.verticalLayout.setContentsMargins(40, 40, 40, 40)
        
        # Appliquer le layout au widget central
        central_widget.setLayout(self.verticalLayout)
        
        # ============================================
        # TITRE ET DESCRIPTION DE L'APPLICATION
        # ============================================
        
        # Créer et configurer le label du titre
        self.label_title = QLabel("SW to PW Consolidator")
        self.label_title.setAlignment(Qt.AlignCenter)
        self.label_title.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                color: #2c3e50;
                padding: 10px;
                border-bottom: 2px solid #3498db;
            }
        """)
        self.verticalLayout.addWidget(self.label_title)
        
        # Créer et configurer le label de description
        self.label_description = QLabel("Outil de consolidation des fichiers SW vers le format PW")
        self.label_description.setAlignment(Qt.AlignCenter)
        self.label_description.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #7f8c8d;
                padding-bottom: 20px;
            }
        """)
        self.verticalLayout.addWidget(self.label_description)
        
        # ============================================
        # GROUPE POUR LA BARRE DE PROGRESSION
        # ============================================
        
        # Créer un groupe pour organiser les éléments de progression
        self.groupBox_progress = QGroupBox("Progression")
        self.groupBox_progress.setAlignment(Qt.AlignCenter)
        
        # Créer un layout vertical pour le groupe de progression
        layout_progress = QVBoxLayout()
        layout_progress.setSpacing(10)
        
        # Créer et configurer la barre de progression
        self.progressBar = QProgressBar()
        self.progressBar.setValue(0)  # Valeur initiale à 0%
        self.progressBar.setAlignment(Qt.AlignCenter)  # Centrer le texte
        self.progressBar.setTextVisible(True)  # Afficher le texte
        self.progressBar.setFormat("%p%")  # Format: pourcentage
        self.progressBar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                text-align: center;
                height: 25px;
            }
            QProgressBar::chunk {
                background-color: #3498db;
                border-radius: 3px;
            }
        """)
        layout_progress.addWidget(self.progressBar)
        
        # Créer et configurer le label du pourcentage
        self.label_percentage = QLabel("0%")
        self.label_percentage.setAlignment(Qt.AlignCenter)
        self.label_percentage.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #2c3e50;
            }
        """)
        layout_progress.addWidget(self.label_percentage)
        
        # Appliquer le layout au groupe de progression
        self.groupBox_progress.setLayout(layout_progress)
        self.verticalLayout.addWidget(self.groupBox_progress)
        
        # ============================================
        # BOUTON PRINCIPAL DE SÉLECTION DE FICHIER
        # ============================================
        
        # Créer et configurer le bouton principal
        self.pushButton = QPushButton("📁 Sélectionner un fichier SW")
        self.pushButton.setMinimumHeight(60)  # Hauteur minimale
        self.pushButton.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border-radius: 8px;
                padding: 15px;
                border: none;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #219653;
            }
            QPushButton:pressed {
                background-color: #1e874b;
            }
            QPushButton:disabled {
                background-color: #95a5a6;
            }
        """)
        self.verticalLayout.addWidget(self.pushButton)
        
        # ============================================
        # GROUPE POUR LES MESSAGES DE STATUT
        # ============================================
        
        # Créer un groupe pour les messages de statut
        self.groupBox_status = QGroupBox("Statut et Messages")
        layout_status = QVBoxLayout()
        
        # Créer et configurer la zone de texte pour les messages
        self.textEdit_status = QTextEdit()
        self.textEdit_status.setReadOnly(True)  # Zone en lecture seule
        self.textEdit_status.setStyleSheet("""
            QTextEdit {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 10px;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 12px;
            }
        """)
        layout_status.addWidget(self.textEdit_status)
        
        # Créer et configurer le label d'icône de statut
        self.label_status_icon = QLabel("⚪ Prêt")
        self.label_status_icon.setStyleSheet("""
            QLabel {
                font-size: 13px;
                font-weight: bold;
                padding: 5px;
            }
        """)
        layout_status.addWidget(self.label_status_icon)
        
        self.groupBox_status.setLayout(layout_status)
        self.verticalLayout.addWidget(self.groupBox_status)
        
        # ============================================
        # GROUPE POUR LES INFORMATIONS DU FICHIER
        # ============================================
        
        # Créer un groupe pour les informations du fichier (masqué par défaut)
        self.groupBox_fileinfo = QGroupBox("Informations du fichier")
        self.groupBox_fileinfo.setVisible(False)
        layout_fileinfo = QVBoxLayout()
        
        # Créer et configurer le label pour le nom du fichier
        self.label_filename = QLabel("Fichier: Aucun fichier sélectionné")
        self.label_filename.setStyleSheet("""
            QLabel {
                padding: 5px;
                color: #2c3e50;
            }
        """)
        layout_fileinfo.addWidget(self.label_filename)
        
        # Créer et configurer le label pour la taille du fichier
        self.label_filesize = QLabel("Taille: -")
        self.label_filesize.setStyleSheet("""
            QLabel {
                padding: 5px;
                color: #2c3e50;
            }
        """)
        layout_fileinfo.addWidget(self.label_filesize)
        
        self.groupBox_fileinfo.setLayout(layout_fileinfo)
        self.verticalLayout.addWidget(self.groupBox_fileinfo)
        
        # ============================================
        # BOUTON POUR OUVRIR LE DOSSIER DE SORTIE
        # ============================================
        
        # Créer et configurer le bouton pour ouvrir le dossier (masqué par défaut)
        self.pushButton_openfolder = QPushButton("📂 Ouvrir le dossier de sortie")
        self.pushButton_openfolder.setVisible(False)
        self.pushButton_openfolder.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.verticalLayout.addWidget(self.pushButton_openfolder)
        
        # Ajouter un espace flexible pour pousser les éléments vers le haut
        self.verticalLayout.addStretch()
        
        # ============================================
        # BARRE DE MENU
        # ============================================
        
        # Créer la barre de menu
        menubar = self.menuBar()
        
        # Créer le menu "Fichier"
        self.menuFichier = menubar.addMenu("Fichier")
        self.actionQuitter = QtWidgets.QAction("Quitter", self)
        self.actionQuitter.setShortcut("Ctrl+Q")  # Raccourci clavier
        self.menuFichier.addAction(self.actionQuitter)
        
        # Créer le menu "Aide"
        self.menuAide = menubar.addMenu("Aide")
        self.actionA_propos = QtWidgets.QAction("À propos", self)
        self.menuAide.addAction(self.actionA_propos)
        
        # ============================================
        # BARRE D'ÉTAT
        # ============================================
        
        # Créer et configurer la barre d'état
        self.statusbar = self.statusBar()
        self.statusbar.setStyleSheet("""
            QStatusBar {
                background-color: #ecf0f1;
                color: #2c3e50;
                font-size: 11px;
            }
        """)
        
        # ============================================
        # VARIABLES GLOBALES DE L'APPLICATION
        # ============================================
        
        # Chemin du dossier de sortie
        self.output_path = ""
        
        # Fichier actuellement sélectionné
        self.current_file = ""
        
        # ============================================
        # CONNEXION DES SIGNAUX AUX SLOTS
        # ============================================
        
        # Connecter le clic du bouton principal à la fonction clicker
        self.pushButton.clicked.connect(self.clicker)
        
        # Connecter le clic du bouton "Ouvrir dossier" à la fonction correspondante
        self.pushButton_openfolder.clicked.connect(self.open_output_folder)
        
        # Connecter l'action "Quitter" à la fermeture de l'application
        self.actionQuitter.triggered.connect(self.close)
        
        # Connecter l'action "À propos" à la fonction correspondante
        self.actionA_propos.triggered.connect(self.show_about)
        
        # Initialiser l'interface utilisateur
        self.reset_ui()
        
        # Afficher la fenêtre
        self.show()
    
    def reset_ui(self):
        """
        Réinitialise l'interface utilisateur à l'état initial
        """
        # Réinitialiser la barre de progression
        self.progressBar.setValue(0)
        self.label_percentage.setText("0%")
        
        # Réinitialiser le statut
        self.label_status_icon.setText("⚪ Prêt")
        self.label_status_icon.setStyleSheet("color: #7f8c8d;")
        
        # Effacer et réinitialiser les messages
        self.textEdit_status.clear()
        self.textEdit_status.append(f"🕒 {time.strftime('%d/%m/%Y %H:%M:%S')} - Application démarrée")
        self.textEdit_status.append("📋 Prêt à traiter un fichier SW")
        
        # Masquer les groupes d'information
        self.groupBox_fileinfo.setVisible(False)
        self.pushButton_openfolder.setVisible(False)
        
        # Réactiver le bouton principal
        self.pushButton.setEnabled(True)
    
    def update_progress(self, value, message=""):
        """
        Met à jour la barre de progression et affiche un message
        
        Args:
            value: Valeur de progression (0-100)
            message: Message optionnel à afficher
        """
        # Mettre à jour la barre de progression
        self.progressBar.setValue(value)
        self.label_percentage.setText(f"{value}%")
        
        # Ajouter le message si fourni
        if message:
            self.textEdit_status.append(message)
        
        # Traiter les événements en attente pour mettre à jour l'interface
        QApplication.processEvents()
    
    def set_status(self, status, color="#7f8c8d"):
        """
        Met à jour le statut de l'application
        
        Args:
            status: Statut à afficher
            color: Couleur du statut
        """
        # Dictionnaire des icônes de statut
        status_icons = {
            "ready": "⚪ Prêt",
            "processing": "🟡 Traitement en cours",
            "success": "🟢 Terminé avec succès",
            "error": "🔴 Erreur",
            "warning": "🟠 Avertissement"
        }
        
        # Définir le texte du statut
        if status in status_icons:
            self.label_status_icon.setText(status_icons[status])
        else:
            self.label_status_icon.setText(status)
        
        # Définir la couleur du statut
        self.label_status_icon.setStyleSheet(f"color: {color};")
        
        # Traiter les événements en attente
        QApplication.processEvents()
    
    def format_file_size(self, size_bytes):
        """
        Formate la taille d'un fichier en unités lisibles
        
        Args:
            size_bytes: Taille en octets
        
        Returns:
            str: Taille formatée (ex: "1.23 MB")
        """
        # Unités de taille
        units = ['B', 'KB', 'MB', 'GB']
        
        # Convertir en unités appropriées
        for unit in units:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        
        # Si la taille est très grande, utiliser TB
        return f"{size_bytes:.2f} TB"
    
    def show_about(self):
        """Affiche la boîte de dialogue À propos"""
        about_text = """
        <h3>SW to PW Consolidator</h3>
        <p>Version 1.0.0</p>
        <p>Outil de consolidation des fichiers SW vers le format PW</p>
        <p>Développé avec PyQt5 et pandas</p>
        <p>© 2025 - Tous droits réservés</p>
        """
        QMessageBox.about(self, "À propos", about_text)
    
    def open_output_folder(self):
        """Ouvre le dossier contenant le fichier généré"""
        # Vérifier si le chemin de sortie existe
        if self.output_path and os.path.exists(self.output_path):
            try:
                # Ouvrir le dossier selon le système d'exploitation
                if platform == "win32":
                    os.startfile(self.output_path)
                elif platform == "darwin":  # macOS
                    subprocess.call(["open", self.output_path])
                else:  # Linux et autres
                    subprocess.call(["xdg-open", self.output_path])
            except Exception as e:
                self.textEdit_status.append(f"⚠ Impossible d'ouvrir le dossier: {str(e)}")
        else:
            self.textEdit_status.append("⚠ Aucun dossier de sortie disponible")
    
    def clicker(self):
        """
        Gère le clic sur le bouton principal
        Cette fonction est le cœur de l'application
        """
        # ============================================
        # ÉTAPE 1: RÉINITIALISATION DE L'INTERFACE
        # ============================================
        
        # Réinitialiser l'interface
        self.reset_ui()
        
        # Définir le statut "Traitement en cours"
        self.set_status("processing", "#f39c12")
        
        # ============================================
        # ÉTAPE 2: SÉLECTION DU FICHIER
        # ============================================
        
        # Afficher le message de sélection
        self.update_progress(0, "📁 Sélection du fichier...")
        
        # Définir les filtres pour la boîte de dialogue
        filters = "Fichiers Excel (*.xls *.xlsx);;Tous les fichiers (*.*)"
        
        # Ouvrir la boîte de dialogue de sélection de fichier
        fname, _ = QFileDialog.getOpenFileName(
            self, 
            "Sélectionnez un fichier SW", 
            "", 
            filters
        )
        
        # Si aucun fichier n'est sélectionné, arrêter
        if not fname:
            self.update_progress(0, "❌ Aucun fichier sélectionné")
            self.set_status("ready")
            return
        
        # ============================================
        # ÉTAPE 3: VÉRIFICATION DE L'EXTENSION
        # ============================================
        
        # Vérifier si le fichier a une extension Excel valide
        if not str(fname).lower().split("/")[-1].endswith(('.xls', '.xlsx')):
            self.update_progress(0, f"❌ Le fichier n'est pas un fichier Excel valide: {fname}")
            self.set_status("error", "#e74c3c")
            return
        
        # ============================================
        # ÉTAPE 4: AFFICHAGE DES INFORMATIONS DU FICHIER
        # ============================================
        
        # Enregistrer le fichier actuel
        self.current_file = fname
        
        # Obtenir la taille du fichier
        file_size = os.path.getsize(fname)
        
        # Mettre à jour les labels d'information
        self.label_filename.setText(f"Fichier: {os.path.basename(fname)}")
        self.label_filesize.setText(f"Taille: {self.format_file_size(file_size)}")
        
        # Afficher le groupe d'information
        self.groupBox_fileinfo.setVisible(True)
        
        # Afficher le message de confirmation
        self.update_progress(0, f"✅ Fichier sélectionné: {os.path.basename(fname)}")
        
        try:
            # ============================================
            # ÉTAPE 5: DÉFINITION DES COLONNES
            # ============================================
            
            # Colonnes cibles (format PowerWeight)
            pw_columns = ["Date heure1", "Véhicule", "Remorque", "Point Passage1 Designation", 
                         "Point Passage2 Designation", "Produit designation", "Poids brut", 
                         "Poids tare", "Poids net", "Tiers / Acconier designation", 
                         "Chargeur designation", "Transporteur designation", "Navire / Origine designation", 
                         "Destination designation", "Montant perçu designation", "Container", 
                         "N° Plomb", "Reste à rembourser designation", "AutoEnlev / Embarq", 
                         "N° Colis", "Poids1", "Type", "Activité", "Poids2", "Chauffeur", 
                         "Chantier", "N° CAP", "Numero", "Numero1", "Point Passage1", 
                         "Chargeur", "Reste à rembourser", "Transporteur", "Type chargeur", 
                         "Chargeur  adresse1", "Type véhicule conteneur accepte", 
                         "Chargeur adresse2", "Chargeur adresse3", "Chargeur code postal", 
                         "Chargeur ville", "Chargeur pays", "Chargeur pays1", "Chargeur siret", 
                         "Type destination", "Type destination designation", "Destination adresse1", 
                         "Destination adresse2", "Destination adresse3", "Destination code postal", 
                         "Destination ville", "Destination pays", "Destination siret", 
                         "Remorque designation", "N° Plomb designation", "N° Colis designation", 
                         "Chauffeur designation", "AutoEnlev / Embarq  designation", "Annulé", 
                         "CAP designation", "N° FID", "Lecteur RFID1", "Lecteur RFID1 Designation", 
                         "Lecture LAPI1", "Date heure2", "Utilisateur 1", "Utilisateur 2"]
            
            # Colonnes sources (format SW) en version slug (sans accents, minuscules)
            # NOTE IMPORTANTE: Les correspondances sont maintenant mieux définies
            
            # =========== CORRESPONDANCE DES COLONNES - DÉBUT ===========
            
            # Listes des colonnes sources SW avec leurs correspondances PW
            # Les indices dans ces listes correspondent aux colonnes pw_columns
            
            # Version slug (sans accents, minuscules)
            sw_columns_slug = ['date-pesee-1', 'heure-pesee-1', 'ndeg-immatriculation', 'remorque', 
                              'pont-de-la-pesee-1', 'pont-de-la-pesee-2', 'produit', 'poids-2', 
                              'poids-1', 'poids-net', 'tier', 'chargeur', 'transporteur', 
                              'origine-navire', 'destination', 'paiement', 'conteneur', 'plomb', 
                              'type-conteneur', 0, 0, 0, 0, 'activite', 0, 'chauffeur', 
                              'ndeg-bon-de-livraison', 'ndeg-colis', 'code-de-pesee', 0, 
                              'pont-de-la-pesee-1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'remorque', 0, 0, 0, 
                              0, 0, 0, 0, 0, 0, 0, 0, 'date-pesee-2', 'heure-pesee-2', 'operateur-1', 'operateur-2']
            
            # Version originale (avec accents)
            sw_columns = ['Date-pesée 1', 'Heure-pesée 1', 'N° immatriculation', 'Remorque', 
                         'Pont de la pesée 1', 'Pont de la pesée 2', 'Produit', 'Poids 2', 
                         'Poids 1', 'Poids net', 'Tier', 'Chargeur', 'Transporteur', 
                         'Origine/Navire', 'Destination', 'Paiement', 'Conteneur', 'Plomb', 
                         'TYPE CONTENEUR', 0, 0, 0, 0, 'ACTIVITE', 0, 'Chauffeur', 
                         'N° Bon de livraison', 'N° COLIS', 'Code de pesée', 0, 
                         'Pont de la pesée 1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
                         0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'Remorque', 0, 0, 0, 
                         0, 0, 0, 0, 0, 0, 0, 0, 'Date-pesée 2', 'Heure-pesée 2', 'Opérateur 1', 'Opérateur 2']
            
            # =========== CORRESPONDANCE DES COLONNES - FIN ===========
            
            # ============================================
            # ÉTAPE 6: CHARGEMENT DU FICHIER EXCEL
            # ============================================
            
            # Afficher le message de chargement
            self.update_progress(25, "📥 Chargement du fichier Excel...")
            
            # Petit délai pour l'affichage
            time.sleep(0.08)
            
            # Forcer la mise à jour de l'interface
            QApplication.processEvents()
            
            # Charger le fichier Excel avec pandas
            df_sw = pd.read_excel(fname)
            
            # Afficher le message de confirmation
            self.update_progress(50, "✅ Chargement du fichier terminé avec succès...")
            
            # Petit délai pour l'affichage
            time.sleep(0.04)
            
            # Forcer la mise à jour de l'interface
            QApplication.processEvents()
            
            # ============================================
            # ÉTAPE 7: VÉRIFICATION DES COLONNES
            # ============================================
            
            # Dictionnaire pour le mapping des colonnes
            column_dict = dict()
            
            # Liste des colonnes manquantes
            missed_columns = []
            
            # Vérifier chaque colonne attendue
            for column in [sw for sw in sw_columns_slug if sw]:
                # Vérifier si la colonne existe dans le fichier (après slugification)
                if column not in [slugify.slugify(k) for k in df_sw.columns.tolist()]:
                    # Ajouter la colonne manquante à la liste
                    missed_columns.append(sw_columns[sw_columns_slug.index(column)])
            
            # Créer le dictionnaire de mapping
            for column in df_sw.columns:
                # Convertir le nom de la colonne en slug
                col_slug = slugify.slugify(str(column))
                
                # Si le slug est dans la liste des colonnes attendues, l'ajouter au mapping
                if col_slug in [k for k in sw_columns_slug if k]:
                    column_dict[column] = col_slug
            
            # Dictionnaire pour les données transformées
            data = dict()
            
            # Renommer les colonnes selon le mapping
            df_sw = df_sw.rename(columns=column_dict)
            
            # Remplacer les valeurs NaN par des chaînes vides
            df_sw = df_sw.fillna('')
            
            # ============================================
            # ÉTAPE 8: VÉRIFICATION DES COLONNES MANQUANTES
            # ============================================
            
            if missed_columns:
                # Construire le message d'erreur
                error_msg = f"❌ Erreur!! Les libellés des colonnes possèdent des erreurs d'orthographe ou sont incomplètes\nVeuillez vérifier le fichier\n\nLes libellés des colonnes manquantes sont: \n"
                for col in missed_columns:
                    error_msg += f"  - {col}\n"
                
                # Afficher le message d'erreur
                self.textEdit_status.append(error_msg)
                
                # Changer le style de la barre de progression en rouge
                self.progressBar.setStyleSheet("""
                    QProgressBar {border: 2px solid red;} 
                    QProgressBar::chunk {background-color: red;}
                """)
                
                # Définir le statut "Erreur"
                self.set_status("error", "#e74c3c")
                return
            
            else:
                # ============================================
                # ÉTAPE 9: TRAITEMENT DES DONNÉES
                # ============================================
                
                # Afficher le message de traitement
                self.update_progress(60, "🔄 Traitement des données...")
                
                # Copier la liste des colonnes sources pour le traitement
                sw_columns_slug_temp = sw_columns_slug.copy()
                
                # Remplacer les zéros par des espaces
                sw_columns_slug_temp = [s if s else " " for s in sw_columns_slug_temp]

                # Fonction pour convertir la date et l'heure au format américain
                def format_datetime_us(date_val, time_val):
                    try:
                        # Gérer les valeurs vides
                        if pd.isna(date_val) or date_val == '' or pd.isna(time_val) or time_val == '':
                            return ""
                        
                        # Convertir la date en datetime avec le format DD/MM/YYYY
                        if isinstance(date_val, str):
                            # Format européen DD/MM/YYYY
                            date_obj = pd.to_datetime(date_val, format='%d/%m/%Y', errors='coerce')
                        else:
                            date_obj = pd.to_datetime(date_val, errors='coerce')
                        
                        # Convertir l'heure en datetime
                        if isinstance(time_val, str):
                            # Format HH:MM:SS
                            time_obj = pd.to_datetime(time_val, format='%H:%M:%S', errors='coerce')
                            if pd.notna(time_obj):
                                time_obj = time_obj.time()
                            else:
                                return ""
                        elif isinstance(time_val, pd.Timestamp):
                            time_obj = time_val.time()
                        else:
                            time_obj = pd.to_datetime(time_val, errors='coerce')
                            if pd.notna(time_obj):
                                time_obj = time_obj.time()
                            else:
                                return ""
                        
                        # Vérifier si les conversions ont réussi
                        if pd.isna(date_obj) or time_obj is None:
                            return ""
                        
                        # Combiner date et heure
                        datetime_combined = pd.Timestamp.combine(date_obj.date(), time_obj)
                        
                        # Formater au format MM/JJ/YYYY HH:MM:SS AM/PM
                        return datetime_combined.strftime('%m/%d/%Y %I:%M:%S %p')
                    except Exception as e:
                        # Retourner une chaîne vide en cas d'erreur
                        return ""
                
                # ============================================
                # ÉTAPE 10: MAPPING MANUEL DES COLONNES
                # ============================================
                # Créer le dictionnaire data en s'assurant de l'ordre des colonnes
                data = {}

                # 1. Colonnes spéciales qui nécessitent une combinaison avec formatage de date
                self.textEdit_status.append(f"🔗 Mapping: 'Date heure1' ← 'date-pesee-1' + 'heure-pesee-1' (format US)")
                # Appliquer le formatage pour Date heure1
                data["Date heure1"] = pd.Series([
                    format_datetime_us(d, h) 
                    for d, h in zip(df_sw["date-pesee-1"], df_sw["heure-pesee-1"])
                ])

                # Colonne 2: Véhicule
                self.textEdit_status.append(f"🔗 Mapping: 'Véhicule' ← 'ndeg-immatriculation'")
                data["Véhicule"] = df_sw["ndeg-immatriculation"]

                # Colonne 3: Remorque  
                self.textEdit_status.append(f"🔗 Mapping: 'Remorque' ← 'remorque'")
                data["Remorque"] = df_sw["remorque"]

                # Colonne 4: Point Passage1 Designation
                self.textEdit_status.append(f"🔗 Mapping: 'Point Passage1 Designation' ← 'pont-de-la-pesee-1'")
                data["Point Passage1 Designation"] = df_sw["pont-de-la-pesee-1"]

                # Colonne 5: Point Passage2 Designation
                self.textEdit_status.append(f"🔗 Mapping: 'Point Passage2 Designation' ← 'pont-de-la-pesee-2'")
                data["Point Passage2 Designation"] = df_sw["pont-de-la-pesee-2"]

                # Colonne 6: Produit designation
                self.textEdit_status.append(f"🔗 Mapping: 'Produit designation' ← 'produit'")
                data["Produit designation"] = df_sw["produit"]

                # Colonne 7: Poids brut
                self.textEdit_status.append(f"🔗 Mapping: 'Poids brut' ← 'poids-2'")
                data["Poids brut"] = df_sw["poids-2"]

                # Colonne 8: Poids tare
                self.textEdit_status.append(f"🔗 Mapping: 'Poids tare' ← 'poids-1'")
                data["Poids tare"] = df_sw["poids-1"]

                # Colonne 9: Poids net
                self.textEdit_status.append(f"🔗 Mapping: 'Poids net' ← 'poids-net'")
                data["Poids net"] = df_sw["poids-net"]

                # Colonne 10: Tiers / Acconier designation
                self.textEdit_status.append(f"🔗 Mapping: 'Tiers / Acconier designation' ← 'tier'")
                data["Tiers / Acconier designation"] = df_sw["tier"]

                # Colonne 11: Chargeur designation
                self.textEdit_status.append(f"🔗 Mapping: 'Chargeur designation' ← 'chargeur'")
                data["Chargeur designation"] = df_sw["chargeur"]

                # Colonne 12: Transporteur designation
                self.textEdit_status.append(f"🔗 Mapping: 'Transporteur designation' ← 'transporteur'")
                data["Transporteur designation"] = df_sw["transporteur"]

                # Colonne 13: Navire / Origine designation
                self.textEdit_status.append(f"🔗 Mapping: 'Navire / Origine designation' ← 'origine-navire'")
                data["Navire / Origine designation"] = df_sw["origine-navire"]

                # Colonne 14: Destination designation
                self.textEdit_status.append(f"🔗 Mapping: 'Destination designation' ← 'destination'")
                data["Destination designation"] = df_sw["destination"]

                # Colonne 15: Montant perçu designation
                self.textEdit_status.append(f"🔗 Mapping: 'Montant perçu designation' ← 'paiement'")
                data["Montant perçu designation"] = df_sw["paiement"]

                # Colonne 16: Container
                self.textEdit_status.append(f"🔗 Mapping: 'Container' ← 'conteneur'")
                data["Container"] = df_sw["conteneur"]

                # Colonne 17: N° Plomb
                self.textEdit_status.append(f"🔗 Mapping: 'N° Plomb' ← 'plomb'")
                data["N° Plomb"] = df_sw["plomb"]

                # Colonne 18: Reste à rembourser designation
                self.textEdit_status.append(f"🔗 Mapping: 'Reste à rembourser designation' ← 'type-conteneur'")
                data["Reste à rembourser designation"] = df_sw["type-conteneur"]

                # Colonne 19: AutoEnlev / Embarq (vide)
                self.textEdit_status.append(f"⚪ Colonne vide: 'AutoEnlev / Embarq'")
                data["AutoEnlev / Embarq"] = pd.Series([""] * len(df_sw))

                # Colonne 20: N° Colis (vide)
                self.textEdit_status.append(f"⚪ Colonne vide: 'N° Colis'")
                data["N° Colis"] = pd.Series([""] * len(df_sw))

                # Colonne 21: Poids1 (vide - doublon de Poids tare)
                self.textEdit_status.append(f"⚪ Colonne vide: 'Poids1'")
                data["Poids1"] = pd.Series([""] * len(df_sw))

                # Colonne 22: Type (vide - doublon de type-conteneur)
                self.textEdit_status.append(f"⚪ Colonne vide: 'Type'")
                data["Type"] = pd.Series([""] * len(df_sw))

                # Colonne 23: Activité
                self.textEdit_status.append(f"🔗 Mapping: 'Activité' ← 'activite'")
                data["Activité"] = df_sw["activite"]

                # Colonne 24: Poids2 (vide - doublon de Poids brut)
                self.textEdit_status.append(f"⚪ Colonne vide: 'Poids2'")
                data["Poids2"] = pd.Series([""] * len(df_sw))

                # Colonne 25: Chauffeur
                self.textEdit_status.append(f"🔗 Mapping: 'Chauffeur' ← 'chauffeur'")
                data["Chauffeur"] = df_sw["chauffeur"]

                # Colonne 26: Chantier
                self.textEdit_status.append(f"🔗 Mapping: 'Chantier' ← 'ndeg-bon-de-livraison'")
                data["Chantier"] = df_sw["ndeg-bon-de-livraison"]

                # Colonne 27: N° CAP
                self.textEdit_status.append(f"🔗 Mapping: 'N° CAP' ← 'ndeg-colis'")
                data["N° CAP"] = df_sw["ndeg-colis"]

                # Colonne 28: Numero
                self.textEdit_status.append(f"🔗 Mapping: 'Numero' ← 'code-de-pesee'")
                data["Numero"] = df_sw["code-de-pesee"]

                # Colonne 29: Numero1 (vide)
                self.textEdit_status.append(f"⚪ Colonne vide: 'Numero1'")
                data["Numero1"] = pd.Series([""] * len(df_sw))

                # Colonne 30: Point Passage1
                self.textEdit_status.append(f"🔗 Mapping: 'Point Passage1' ← 'pont-de-la-pesee-1'")
                data["Point Passage1"] = df_sw["pont-de-la-pesee-1"]

                # Colonne 31: Chargeur (vide - doublon)
                self.textEdit_status.append(f"⚪ Colonne vide: 'Chargeur'")
                data["Chargeur"] = pd.Series([""] * len(df_sw))

                # Colonne 32: Reste à rembourser (vide - doublon)
                self.textEdit_status.append(f"⚪ Colonne vide: 'Reste à rembourser'")
                data["Reste à rembourser"] = pd.Series([""] * len(df_sw))

                # Colonne 33: Transporteur (vide - doublon)
                self.textEdit_status.append(f"⚪ Colonne vide: 'Transporteur'")
                data["Transporteur"] = pd.Series([""] * len(df_sw))

                # Colonnes 34-51: Toutes vides
                for col in ["Type chargeur", "Chargeur  adresse1", "Type véhicule conteneur accepte", 
                            "Chargeur adresse2", "Chargeur adresse3", "Chargeur code postal", 
                            "Chargeur ville", "Chargeur pays", "Chargeur pays1", "Chargeur siret", 
                            "Type destination", "Type destination designation", "Destination adresse1", 
                            "Destination adresse2", "Destination adresse3", "Destination code postal", 
                            "Destination ville", "Destination pays", "Destination siret"]:
                    self.textEdit_status.append(f"⚪ Colonne vide: '{col}'")
                    data[col] = pd.Series([""] * len(df_sw))

                # Colonne 52: Remorque designation (doublon)
                self.textEdit_status.append(f"🔗 Mapping: 'Remorque designation' ← 'remorque'")
                data["Remorque designation"] = df_sw["remorque"]

                # Colonne 53: N° Plomb designation (doublon)
                self.textEdit_status.append(f"🔗 Mapping: 'N° Plomb designation' ← 'plomb'")
                data["N° Plomb designation"] = df_sw["plomb"]

                # Colonne 54: N° Colis designation (vide)
                self.textEdit_status.append(f"⚪ Colonne vide: 'N° Colis designation'")
                data["N° Colis designation"] = pd.Series([""] * len(df_sw))

                # Colonne 55: Chauffeur designation (doublon)
                self.textEdit_status.append(f"🔗 Mapping: 'Chauffeur designation' ← 'chauffeur'")
                data["Chauffeur designation"] = df_sw["chauffeur"]

                # Colonne 56: AutoEnlev / Embarq  designation
                self.textEdit_status.append(f"🔗 Mapping: 'AutoEnlev / Embarq  designation' ← 'remorque'")
                data["AutoEnlev / Embarq  designation"] = df_sw["remorque"]

                # Colonnes 57-63: Toutes vides
                for col in ["Annulé", "CAP designation", "N° FID", "Lecteur RFID1", 
                            "Lecteur RFID1 Designation", "Lecture LAPI1"]:
                    self.textEdit_status.append(f"⚪ Colonne vide: '{col}'")
                    data[col] = pd.Series([""] * len(df_sw))

                # Colonne 64: Date heure2
                self.textEdit_status.append(f"🔗 Mapping: 'Date heure2' ← 'date-pesee-2' + 'heure-pesee-2' (format US)")
                data["Date heure2"] = pd.Series([
                    format_datetime_us(d, h) 
                    for d, h in zip(df_sw["date-pesee-2"], df_sw["heure-pesee-2"])
                ])

                # Colonne 65: Utilisateur 1
                self.textEdit_status.append(f"🔗 Mapping: 'Utilisateur 1' ← 'operateur-1'")
                data["Utilisateur 1"] = df_sw["operateur-1"]

                # Colonne 66: Utilisateur 2
                self.textEdit_status.append(f"🔗 Mapping: 'Utilisateur 2' ← 'operateur-2'")
                data["Utilisateur 2"] = df_sw["operateur-2"]
                
                # ============================================
                # ÉTAPE 11: FIN DU TRAITEMENT
                # ============================================
                
                # Afficher le message de confirmation
                self.update_progress(75, "✅ Traitement des données terminé")
                
                # Petit délai pour l'affichage
                time.sleep(0.05)
                
                # Forcer la mise à jour de l'interface
                QApplication.processEvents()
                
                # ============================================
                # ÉTAPE 12: CRÉATION DU DATAFRAME FINAL
                # ============================================
                
                # Créer le DataFrame à partir du dictionnaire
                dataframe = pd.DataFrame.from_dict(data)
                
                # Définir les noms des colonnes
                dataframe.columns = pw_columns
                
                # ============================================
                # ÉTAPE 13: GÉNÉRATION DU NOM DE FICHIER
                # ============================================
                
                # Afficher le message de génération
                self.update_progress(85, "💾 Génération du fichier Excel consolidé...")
                
                # ============================================
                # ÉTAPE 14: GESTION DES FICHIERS EXISTANTS
                # ============================================
                
                # Générer le nom de base du document
                if platform.lower().__contains__("win"):
                    # Pour Windows, utiliser split('/')
                    base_name = fname.split('/')[-1].split('.')[0].replace(" ", "_")
                else:
                    # Pour les autres systèmes, utiliser os.path
                    base_name = os.path.basename(fname).split('.')[0].replace(" ", "_")
                
                # Définir le préfixe du fichier de sortie
                prefix = "CONSOLIDE_"
                
                # Déterminer le répertoire de sortie
                output_dir = os.path.dirname(fname) or os.getcwd()
                
                # Nom de base du fichier de sortie
                base_output_filename = f"{prefix}{base_name}.xlsx"
                
                # Chemin complet initial
                output_path = os.path.join(output_dir, base_output_filename)
                
                # ============================================
                # ÉTAPE 15: VÉRIFICATION ET NUMÉROTATION
                # ============================================
                
                # Vérifier si le fichier existe déjà
                if os.path.exists(output_path):
                    # Initialiser le compteur
                    counter = 1
                    
                    # Générer un nouveau nom avec numéro
                    while True:
                        # Créer le nouveau nom avec numéro
                        new_filename = f"{prefix}{base_name}_{counter}.xlsx"
                        new_output_path = os.path.join(output_dir, new_filename)
                        
                        # Vérifier si ce nom est disponible
                        if not os.path.exists(new_output_path):
                            # Utiliser ce nom
                            output_filename = new_filename
                            output_path = new_output_path
                            break
                        
                        # Incrémenter le compteur
                        counter += 1
                else:
                    # Utiliser le nom de base
                    output_filename = base_output_filename
                
                # ============================================
                # ÉTAPE 16: SAUVEGARDE DU FICHIER
                # ============================================
                
                # Sauvegarder le DataFrame en fichier Excel
                try:
                    # Essayer d'enregistrer dans le répertoire courant
                    dataframe.to_excel(output_path, index=False)
                    self.output_path = os.path.dirname(os.path.abspath(output_path))
                except Exception as e:
                    # Si échec, essayer dans le répertoire du fichier source
                    output_dir = os.path.dirname(fname) or os.getcwd()
                    output_path = os.path.join(output_dir, output_filename)
                    dataframe.to_excel(output_path, index=False)
                    self.output_path = output_dir
                
                # ============================================
                # ÉTAPE 17: FINALISATION
                # ============================================
                
                # Petit délai pour l'affichage
                time.sleep(0.06)
                
                # Forcer la mise à jour de l'interface
                QApplication.processEvents()
                
                # Afficher le message de fin
                self.update_progress(100, "✅ Fin de tâche...")
                
                # Définir le statut "Succès"
                self.set_status("success", "#27ae60")
                
                # ============================================
                # ÉTAPE 18: AFFICHAGE DES STATISTIQUES
                # ============================================
                
                # Afficher les statistiques du traitement
                self.textEdit_status.append(f"\n📈 Statistiques du traitement:")
                self.textEdit_status.append(f"   • Lignes traitées: {len(dataframe):,}")
                self.textEdit_status.append(f"   • Colonnes générées: {len(dataframe.columns)}")
                self.textEdit_status.append(f"   • Fichier généré: {output_filename}")
                self.textEdit_status.append(f"   • Emplacement: {os.path.abspath(output_path)}")
                
                # Ajouter un message si un fichier existant a été renommé
                if output_filename != base_output_filename:
                    self.textEdit_status.append(f"   • Note: Le fichier a été renommé pour éviter l'écrasement")
                
                # Afficher un récapitulatif des nouvelles correspondances
                self.textEdit_status.append(f"\n🎯 Nouvelles correspondances ajoutées:")
                self.textEdit_status.append(f"   • 'Date heure2' ← 'date-pesee-2' + 'heure-pesee-2'")
                self.textEdit_status.append(f"   • 'Utilisateur 1' ← 'operateur-1'")
                self.textEdit_status.append(f"   • 'Utilisateur 2' ← 'operateur-2'")
                
                # ============================================
                # ÉTAPE 19: AFFICHAGE DU BOUTON "OUVRIR DOSSIER"
                # ============================================
                
                # Afficher le bouton pour ouvrir le dossier
                self.pushButton_openfolder.setVisible(True)
                
        # ============================================
        # GESTION DES EXCEPTIONS
        # ============================================
        
        except pd.errors.EmptyDataError:
            # Fichier Excel vide
            self.update_progress(0, "❌ Le fichier Excel est vide")
            self.set_status("error", "#e74c3c")
            
        except pd.errors.ParserError:
            # Erreur de parsing du fichier Excel
            self.update_progress(0, "❌ Erreur de parsing du fichier Excel")
            self.set_status("error", "#e74c3c")
            
        except PermissionError:
            # Permission refusée pour écrire le fichier
            self.update_progress(0, "❌ Permission refusée pour écrire le fichier")
            self.set_status("error", "#e74c3c")
            
        except Exception as e:
            # Erreur inattendue
            self.update_progress(0, f"❌ Erreur inattendue: {str(e)}")
            
            # Afficher les colonnes attendues pour aider au débogage
            self.textEdit_status.append(f"\nLes libellés des colonnes attendues sont:\n")
            for i, col in enumerate(sw_columns, 1):
                if col != 0:  # Ne pas afficher les colonnes vides
                    self.textEdit_status.append(f"  {i:2d}. {col}")
            
            # Changer le style de la barre de progression en rouge
            self.progressBar.setStyleSheet("""
                QProgressBar {border: 2px solid red;} 
                QProgressBar::chunk {background-color: red;}
            """)
            
            # Définir le statut "Erreur"
            self.set_status("error", "#e74c3c")


# ============================================
# POINT D'ENTRÉE DE L'APPLICATION
# ============================================

if __name__ == "__main__":
    # Initialiser l'application Qt
    app = QApplication(sys.argv)
    
    # Définir le style de l'application
    app.setStyle("Fusion")
    
    # Créer et afficher la fenêtre principale
    UIWindow = UI()
    
    # Démarrer la boucle d'événements de l'application
    sys.exit(app.exec_())