# from PyQt5 import QtWidgets, uic
# from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QWidget, QVBoxLayout, QProgressBar, QDialog
# import sys
# import pandas as pd
# import slugify
# import time
# from sys import platform

# def is_duplicates(item, list_):
#     list_ = [slugify.slugify(i) for i in list_]
#     indexes = [i for i in list_ if slugify.slugify(item) == i]
#     return len(indexes) > 1


# class UI(QMainWindow):
# 	def __init__(self):
# 		super(UI, self).__init__()

# 		#Load the ui file
# 		uic.loadUi("sw_pw_dialog.ui", self)
# 		self.setWindowTitle("SW_PW_consolidator")

# 		# Define our widgets
# 		self.button = self.findChild(QPushButton, "pushButton")
# 		self.label = self.findChild(QLabel, "label")

# 		# Click the Dropdown Box
# 		self.button.clicked.connect(self.clicker)
# 		self.show()

# 	def clicker(self):
# 		self.label.setText("")
# 		self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid gray;} QProgressBar::chunk {background-color: green;}""")
# 		self.progressBar.setValue(0)
# 		QApplication.processEvents()
# 		fname, _ = QFileDialog.getOpenFileName(self, "Téléchargez un fichier SW", "", "Excel Files(*.xls, *xlsx)")		
# 		if fname:
# 			# Output file name to screen
# 			if not str(fname).lower().split("/")[-1].endswith(('.xls', '.xlsx')):
# 				self.label.setText("Ce fichier n'est pas un fichier excel").setStyleSheet("color: red;")
# 				self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid red;} QProgressBar::chunk {background-color: red;}""")
# 				return
# 			else:			
# 				pw_columns = ["Date heure1", "Véhicule", "Remorque", "Point Passage1 Designation", "Point Passage2 Designation",  "Produit designation", "Poids brut", "Poids tare", "Poids net", "Tiers / Acconier designation", "Chargeur designation", "Transporteur designation", "Navire / Origine designation", "Destination designation", "Montant perçu designation", "Container", "N° Plomb", "Reste à rembourser designation", "AutoEnlev / Embarq", "N° Colis", "Poids1", "Type", "Activité", "Poids2", "Chauffeur", "Chantier", "N° CAP", "Numero", "Numero1", "Point Passage1", "Chargeur", "Reste à rembourser", "Transporteur", "Type chargeur", "Chargeur  adresse1", "Type véhicule conteneur accepte", "Chargeur adresse2", "Chargeur adresse3", "Chargeur code postal", "Chargeur ville", "Chargeur pays", "Chargeur pays1", "Chargeur siret", "Type destination", "Type destination designation", "Destination adresse1", "Destination adresse2", "Destination adresse3", "Destination code postal", "Destination ville", "Destination pays", "Destination siret", "Remorque designation", "N° Plomb designation", "N° Colis designation", "Chauffeur designation", "AutoEnlev / Embarq  designation", "Annulé", "CAP designation", "N° FID", "Lecteur RFID1", "Lecteur RFID1 Designation", "Lecture LAPI1", "Date heure2", "Utilisateur 1", "Utilisateur 2"]

# 				sw_columns_slug = ['date-pesee-1', 'heure-pesee-1', 'ndeg-immatriculation', 'remorque', 'pont-de-la-pesee-1', 'pont-de-la-pesee-2', 'produit', 'poids-2', 'poids-1', 'poids-net', 'tier', 'chargeur', 'transporteur', 'origine-navire', 'destination', 'paiement', 'conteneur', 'plomb', 'type-conteneur', 0, 0, 0, 0, 'activite', 0, 'chauffeur', 'ndeg-bon-de-livraison', 'ndeg-colis', 'code-de-pesee', 0, 'pont-de-la-pesee-1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'remorque', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'date-pesee-2', 'heure-pesee-2', 'operateur-1', 'operateur-2']

# 				sw_columns = ['Date-pesée 1', 'Heure-pesée 1', 'N° immatriculation', 'Remorque', 'Pont de la pesée 1', 'Pont de la pesée 2', 'Produit', 'Poids 2', 'Poids 1', 'Poids net', 'Tier', 'Chargeur', 'Transporteur', 'Origine/Navire', 'Destination', 'Paiement', 'Conteneur', 'Plomb', 'TYPE CONTENEUR', 0, 0, 0, 0, 'ACTIVITE', 0, 'Chauffeur', 'N° Bon de livraison', 'N° COLIS', 'Code de pesée', 0, 'Pont de la pesée 1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'Remorque', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'Date-pesée 2', 'Heure-pesée 2', 'Opérateur 1', 'Opérateur 2']

# 				self.label.setText("Chargement du fichier Excel...\n")
# 				time.sleep(0.08)
# 				self.progressBar.setValue(25)
# 				QApplication.processEvents()

# 				try:
# 					df_sw = pd.read_excel(fname)
# 					self.label.setText("Chargement du fichier terminé avec succès...\n\n")
# 					time.sleep(0.04)
# 					self.progressBar.setValue(50)
# 					QApplication.processEvents()
# 					column_dict = dict()
# 					missed_columns = []
# 					for column in [sw for sw in sw_columns_slug if sw]:
# 						if column not in [slugify.slugify(k) for k in df_sw.columns.tolist()]:
# 							missed_columns.append(sw_columns[sw_columns_slug.index(column)])
# 					for column in df_sw.columns:
# 						if slugify.slugify(column) in [k for k in sw_columns_slug if k]:
# 							column_dict[column] = slugify.slugify(column)
# 					data = dict()
# 					self.label.setText("\n")
# 					df_sw = df_sw.rename(columns=column_dict)
# 					df_sw = df_sw.fillna('')
# 					self.label.setText("\n")
# 					if missed_columns:
# 						self.label.setText(f"Erreur!! Les libellés des colonnes possèdent des erreurs d'orthographe ou sont incomplètes\nVeuillez vérifier le fichier\n\nLes libellés des colonnes manquantes sont: \n{",".join(missed_columns)}\n")
# 						self.label.setStyleSheet("color: red;")
# 						self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid red;} QProgressBar::chunk {background-color: red;}""")
# 						QApplication.processEvents()
# 						return
# 					else:
# 						sw_columns_slug = [s if s else " "  for s in sw_columns_slug ]
# 						for k,i in zip(pw_columns, range(pw_columns.__len__())):
# 							# Loop on headers of PowerWeight columns
# 							if sw_columns_slug[i].__contains__("date"):
# 							    data[k] = pd.Series([f"{p} {m}" for p, m  in zip(df_sw[sw_columns_slug[i]], df_sw["heure-pesee-" + sw_columns_slug[i].split('-')[-1]])])
# 							    sw_columns_slug.pop(sw_columns_slug.index("heure-pesee-" + sw_columns_slug[i].split('-')[-1]))
# 							else :
# 							    if is_duplicates(k, pw_columns):
# 							        # Special treatment for duplicated columns
# 							        if i < pw_columns.__len__() - 1 and pw_columns[i] == pw_columns[i + 1]:
# 							            data[k + "2"] = " "
# 							            data[k] = " "
# 							        else:
# 							            continue
# 							    else:
# 							        try:
# 							            data[k] = df_sw[sw_columns_slug[i]]
# 							        except:
# 							            data[k] = " "
# 						dataframe = pd.DataFrame.from_dict(data)
# 						# self.label.setText(dataframe.columns)
# 						# self.label.setText("\n")
# 						# self.label.setText(pw_columns)
# 						dataframe.columns = pw_columns
# 						time.sleep(0.05)
# 						self.progressBar.setValue(75)
# 						QApplication.processEvents()
# 						self.label.setText("Génération du fichier Excel consolidé...")
# 						if platform.lower().__contains__("win"):
# 							document_name = fname.split('/')[-1].split('.')[0].replace(" ", "_")
# 						try:
# 							dataframe.to_excel(f"CONSOLIDE_{document_name}.xlsx", index=False)
# 						except:
# 							dataframe.to_excel(f"{'/'.join(fname.split('/')[:-1])}/CONSOLIDE_{document_name}.xlsx", index=False)
# 						time.sleep(0.06)
# 						self.label.setText("Fin de tâche...\n\n")
# 						self.progressBar.setValue(100)
# 						QApplication.processEvents()
# 						self.label.setStyleSheet("color: blue;")
# 				except Exception as e:
# 					self.label.setText(e)
# 					self.label.setText(f"\nLes libellés des colonnes attendues sont:\n {sw_columns}")
# 					self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid red;} QProgressBar::chunk {background-color: red;}""")
# 					return
# 		else:
# 			return
		


# if __name__ == "__main__":

# 	# Initialize The App
# 	app = QApplication(sys.argv)
# 	UIWindow = UI()
# 	app.exec_()
# 	sys.exit(app.exec_())

from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QWidget, QVBoxLayout, QProgressBar, QDialog
import sys
import pandas as pd
import slugify
import time
from sys import platform

def is_duplicates(item, list_):
    list_ = [slugify.slugify(i) for i in list_]
    indexes = [i for i in list_ if slugify.slugify(item) == i]
    return len(indexes) > 1


class UI(QMainWindow):
	def __init__(self):
		super(UI, self).__init__()

		#Load the ui file
		uic.loadUi("sw_pw_dialog.ui", self)
		self.setWindowTitle("SW_PW_consolidator")

		# Define our widgets
		self.button = self.findChild(QPushButton, "pushButton")
		self.label = self.findChild(QLabel, "label")

		# Click the Dropdown Box
		self.button.clicked.connect(self.clicker)
		self.show()

	def clicker(self):
		self.label.setText("")
		self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid gray;} QProgressBar::chunk {background-color: green;}""")
		self.progressBar.setValue(0)
		QApplication.processEvents()
		fname, _ = QFileDialog.getOpenFileName(self, "Téléchargez un fichier SW", "", "Excel Files(*.xls, *xlsx)")		
		if fname:
			# Output file name to screen
			if not str(fname).lower().split("/")[-1].endswith(('.xls', '.xlsx')):
				self.label.setText("Ce fichier n'est pas un fichier excel").setStyleSheet("color: red;")
				self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid red;} QProgressBar::chunk {background-color: red;}""")
				return
			else:			
				pw_columns = ["Date heure1", "Véhicule", "Remorque", "Point Passage1 Designation", "Point Passage2 Designation",  "Produit designation", "Poids brut", "Poids tare", "Poids net", "Tiers / Acconier designation", "Chargeur designation", "Transporteur designation", "Navire / Origine designation", "Destination designation", "Montant perçu designation", "Container", "N° Plomb", "Reste à rembourser designation", "AutoEnlev / Embarq", "N° Colis", "Poids1", "Type", "Activité", "Poids2", "Chauffeur", "Chantier", "N° CAP", "Numero", "Numero1", "Point Passage1", "Chargeur", "Reste à rembourser", "Transporteur", "Type chargeur", "Chargeur  adresse1", "Type véhicule conteneur accepte", "Chargeur adresse2", "Chargeur adresse3", "Chargeur code postal", "Chargeur ville", "Chargeur pays", "Chargeur pays1", "Chargeur siret", "Type destination", "Type destination designation", "Destination adresse1", "Destination adresse2", "Destination adresse3", "Destination code postal", "Destination ville", "Destination pays", "Destination siret", "Remorque designation", "N° Plomb designation", "N° Colis designation", "Chauffeur designation", "AutoEnlev / Embarq  designation", "Annulé", "CAP designation", "N° FID", "Lecteur RFID1", "Lecteur RFID1 Designation", "Lecture LAPI1", "Date heure2", "Utilisateur 1", "Utilisateur 2"]

				sw_columns_slug = ['date-pesee-1', 'heure-pesee-1', 'ndeg-immatriculation', 'remorque', 'pont-de-la-pesee-1', 'pont-de-la-pesee-2', 'produit', 'poids-2', 'poids-1', 'poids-net', 'tier', 'chargeur', 'transporteur', 'origine-navire', 'destination', 'paiement', 'conteneur', 'plomb', 'type-conteneur', 0, 0, 0, 0, 'activite', 0, 'chauffeur', 'ndeg-bon-de-livraison', 'ndeg-colis', 'code-de-pesee', 0, 'pont-de-la-pesee-1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'remorque', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'date-pesee-2', 'heure-pesee-2', 'operateur-1', 'operateur-2']

				sw_columns = ['Date-pesée 1', 'Heure-pesée 1', 'N° immatriculation', 'Remorque', 'Pont de la pesée 1', 'Pont de la pesée 2', 'Produit', 'Poids 2', 'Poids 1', 'Poids net', 'Tier', 'Chargeur', 'Transporteur', 'Origine/Navire', 'Destination', 'Paiement', 'Conteneur', 'Plomb', 'TYPE CONTENEUR', 0, 0, 0, 0, 'ACTIVITE', 0, 'Chauffeur', 'N° Bon de livraison', 'N° COLIS', 'Code de pesée', 0, 'Pont de la pesée 1', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'Remorque', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 'Date-pesée 2', 'Heure-pesée 2', 'Opérateur 1', 'Opérateur 2']

				self.label.setText("Chargement du fichier Excel...\n")
				time.sleep(0.08)
				self.progressBar.setValue(25)
				QApplication.processEvents()

				try:
					df_sw = pd.read_excel(fname)
					self.label.setText("Chargement du fichier terminé avec succès...\n\n")
					time.sleep(0.04)
					self.progressBar.setValue(50)
					QApplication.processEvents()
					column_dict = dict()
					missed_columns = []
					for column in [sw for sw in sw_columns_slug if sw]:
						if column not in [slugify.slugify(k) for k in df_sw.columns.tolist()]:
							missed_columns.append(sw_columns[sw_columns_slug.index(column)])
					for column in df_sw.columns:
						if slugify.slugify(column) in [k for k in sw_columns_slug if k]:
							column_dict[column] = slugify.slugify(column)
					data = dict()
					self.label.setText("\n")
					df_sw = df_sw.rename(columns=column_dict)
					df_sw = df_sw.fillna('')
					self.label.setText("\n")
					if missed_columns:
						self.label.setText(f"Erreur!! Les libellés des colonnes possèdent des erreurs d'orthographe ou sont incomplètes\nVeuillez vérifier le fichier\n\nLes libellés des colonnes manquantes sont: \n{','.join(missed_columns)}\n")
						self.label.setStyleSheet("color: red;")
						self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid red;} QProgressBar::chunk {background-color: red;}""")
						QApplication.processEvents()
						return
					else:
						sw_columns_slug = [s if s else " "  for s in sw_columns_slug ]
						for k,i in zip(pw_columns, range(pw_columns.__len__())):
							# Loop on headers of PowerWeight columns
							if sw_columns_slug[i].__contains__("date"):
							    data[k] = pd.Series([f"{p} {m}" for p, m  in zip(df_sw[sw_columns_slug[i]], df_sw["heure-pesee-" + sw_columns_slug[i].split('-')[-1]])])
							    sw_columns_slug.pop(sw_columns_slug.index("heure-pesee-" + sw_columns_slug[i].split('-')[-1]))
							else :
							    if is_duplicates(k, pw_columns):
							        # Special treatment for duplicated columns
							        if i < pw_columns.__len__() - 1 and pw_columns[i] == pw_columns[i + 1]:
							            data[k + "2"] = " "
							            data[k] = " "
							        else:
							            continue
							    else:
							        try:
							            data[k] = df_sw[sw_columns_slug[i]]
							        except:
							            data[k] = " "
						dataframe = pd.DataFrame.from_dict(data)
						# self.label.setText(dataframe.columns)
						# self.label.setText("\n")
						# self.label.setText(pw_columns)
						dataframe.columns = pw_columns
						time.sleep(0.05)
						self.progressBar.setValue(75)
						QApplication.processEvents()
						self.label.setText("Génération du fichier Excel consolidé...")
						if platform.lower().__contains__("win"):
							document_name = fname.split('/')[-1].split('.')[0].replace(" ", "_")
						try:
							dataframe.to_excel(f"CONSOLIDE_{document_name}.xlsx", index=False)
						except:
							dataframe.to_excel(f"{'/'.join(fname.split('/')[:-1])}/CONSOLIDE_{document_name}.xlsx", index=False)
						time.sleep(0.06)
						self.label.setText("Fin de tâche...\n\n")
						self.progressBar.setValue(100)
						QApplication.processEvents()
						self.label.setStyleSheet("color: blue;")
				except Exception as e:
					self.label.setText(str(e))
					self.label.setText(f"\nLes libellés des colonnes attendues sont:\n {sw_columns}")
					self.progressBar.setStyleSheet("""QProgressBar {border: 2px solid red;} QProgressBar::chunk {background-color: red;}""")
					return
		else:
			return
		


if __name__ == "__main__":

	# Initialize The App
	app = QApplication(sys.argv)
	UIWindow = UI()
	app.exec_()