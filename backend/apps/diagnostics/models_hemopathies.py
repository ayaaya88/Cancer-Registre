"""
Modèles Django pour les diagnostics oncologiques
ENRICHI pour les hémopathies malignes
"""

from django.db import models
from django.contrib.auth import get_user_model
from apps.patients.models import Patient

User = get_user_model()


# ═══════════════════════════════════════════════════════════════════════════
# MODÈLE PRINCIPAL : DIAGNOSTIC
# ═══════════════════════════════════════════════════════════════════════════

class Diagnostic(models.Model):
    """Diagnostic oncologique avec support hémopathies malignes"""
    
    class TypeDiagnostic(models.TextChoices):
        INITIAL = 'initial', 'Initial'
        RECIDIVE = 'recidive', 'Récidive'
        NOUVEAU_PRIMITIF = 'nouveau_primitif', 'Nouveau primitif'
        METASTASE = 'metastase', 'Métastase'
        PROGRESSION = 'progression', 'Progression'
    
    class CategorieCancer(models.TextChoices):
        SOLIDE = 'solide', 'Tumeur solide'
        LIQUIDE = 'liquide', 'Hémopathie maligne (cancer liquide)'
    
    class TypeHemopathie(models.TextChoices):
        # Lymphomes
        LYMPHOME_NH = 'lymphome_non_hodgkinien', 'Lymphome non Hodgkinien'
        LYMPHOME_H = 'lymphome_hodgkin', 'Lymphome de Hodgkin'
        
        # Gammapathies
        MYELOME = 'myelome_multiple', 'Myélome multiple (Maladie de Kahler)'
        WALDENSTROM = 'maladie_waldenstrom', 'Maladie de Waldenström'
        
        # Leucémies chroniques
        LLC = 'leucemie_lymphoide_chronique', 'Leucémie Lymphoïde Chronique'
        LMC = 'leucemie_myeloide_chronique', 'Leucémie Myéloïde Chronique'
        
        # Leucémies aiguës
        LAM = 'leucemie_aigue_myeloide', 'Leucémie Aiguë Myéloïde'
        LAL = 'leucemie_aigue_lymphoide', 'Leucémie Aiguë Lymphoïde'
        
        # Syndromes myéloprolifératifs
        POLYGLOBULIE = 'polyglobulie_vaquez', 'Polyglobulie de Vaquez'
        THROMBOCYTEMIE = 'thrombocytemie_essentielle', 'Thrombocytémie Essentielle'
        MYELOFIBROSE = 'myelofibrose_primitive', 'Myélofibrose Primitive'
        SMP_INCLASSABLE = 'smp_inclassable', 'SMP Inclassable'
        
        # Autres
        SMD = 'syndromes_myelodysplasiques', 'Syndromes Myélodysplasiques'
        TRICHOLEUCOCYTES = 'leucemie_tricholeucocytes', 'Leucémie à Tricholeucocytes'
    
    # ─────────────────────────────────────────────────────────────────────────
    # CHAMPS DE BASE
    # ─────────────────────────────────────────────────────────────────────────
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='diagnostics')
    etablissement_diagnostic = models.CharField(max_length=200)
    date_diagnostic = models.DateField()
    date_premier_symptome = models.DateField(null=True, blank=True)
    type_diagnostic = models.CharField(max_length=20, choices=TypeDiagnostic.choices)
    categorie_cancer = models.CharField(max_length=10, choices=CategorieCancer.choices)
    
    # ─────────────────────────────────────────────────────────────────────────
    # SPÉCIFIQUE HÉMOPATHIES
    # ─────────────────────────────────────────────────────────────────────────
    type_hemopathie = models.CharField(
        max_length=50, 
        choices=TypeHemopathie.choices, 
        null=True, 
        blank=True,
        help_text="Type précis d'hémopathie maligne (si categorie = liquide)"
    )
    
    # ICD-O-3 (pour tumeurs solides principalement)
    topographie = models.ForeignKey(
        'TopographieICD', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        help_text="Localisation anatomique (surtout tumeurs solides)"
    )
    morphologie = models.ForeignKey(
        'MorphologieICD', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True
    )
    
    # ─────────────────────────────────────────────────────────────────────────
    # EXAMENS DIAGNOSTIQUES
    # ─────────────────────────────────────────────────────────────────────────
    base_diagnostic = models.CharField(
        max_length=1,
        choices=[
            ('0', '0 - Clinique seul'),
            ('1', '1 - Clinique + examens complémentaires'),
            ('2', '2 - Chirurgie exploratrice sans histologie'),
            ('4', '4 - Marqueurs biochimiques'),
            ('5', '5 - Cytologie'),
            ('6', '6 - Histologie de métastase'),
            ('7', '7 - Histologie de la tumeur primitive'),
            ('9', '9 - Inconnu'),
        ],
        default='7'
    )
    
    # ─────────────────────────────────────────────────────────────────────────
    # MÉTADONNÉES
    # ─────────────────────────────────────────────────────────────────────────
    observations = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    cree_par = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        db_table = 'diagnostics'
        ordering = ['-date_diagnostic']
        verbose_name = 'Diagnostic'
        verbose_name_plural = 'Diagnostics'
    
    def __str__(self):
        if self.categorie_cancer == 'liquide' and self.type_hemopathie:
            return f"[{self.patient.registration_number}] {self.get_type_hemopathie_display()}"
        elif self.topographie:
            return f"[{self.patient.registration_number}] {self.topographie.libelle}"
        return f"Diagnostic #{self.id}"


# ═══════════════════════════════════════════════════════════════════════════
# EXAMENS HÉMATOLOGIQUES
# ═══════════════════════════════════════════════════════════════════════════

class ExamenHematologique(models.Model):
    """Examens biologiques et d'imagerie pour hémopathies"""
    
    class TypeExamen(models.TextChoices):
        # Biologie standard
        NFS = 'nfs', 'NFS (Numération Formule Sanguine)'
        FROTTIS = 'frottis', 'Frottis de sang périphérique'
        VS = 'vs', 'VS (Vitesse de sédimentation)'
        CRP = 'crp', 'CRP'
        LDH = 'ldh', 'LDH'
        
        # Biologie médullaire
        MYELOGRAMME = 'myelogramme', 'Myélogramme'
        BOM = 'bom', 'Biopsie ostéomédullaire (BOM)'
        CYTOCHIMIE = 'cytochimie', 'Cytochimie médullaire'
        PERLS = 'perls', 'Coloration de Perls'
        
        # Immunophénotypage
        CYTOMETRIE_SANG = 'cytometrie_sang', 'Cytométrie en flux sanguine'
        CYTOMETRIE_MOELLE = 'cytometrie_moelle', 'Cytométrie en flux médullaire'
        IMMUNOHISTO = 'immunohisto', 'Immunohistochimie'
        
        # Cytogénétique
        CARYOTYPE = 'caryotype', 'Caryotype médullaire'
        FISH = 'fish', 'FISH'
        PCR = 'pcr', 'PCR quantitative'
        NGS = 'ngs', 'NGS (Séquençage nouvelle génération)'
        BIOLOGIE_MOL = 'biologie_mol', 'Biologie moléculaire'
        
        # Protéines sériques
        EPS = 'eps', 'Électrophorèse des protéines sériques'
        IMMUNOFIXATION = 'immunofixation', 'Immunofixation'
        FREE_LIGHT_CHAIN = 'flc', 'Free Light Chain'
        
        # Autres marqueurs
        EPO = 'epo', 'Érythropoïétine'
        CALCIUM = 'calcium', 'Calcémie'
        CREATININE = 'creatinine', 'Créatininémie'
        
        # Imagerie
        RX_STANDARD = 'rx_standard', 'Radiographie standard'
        TDM = 'tdm', 'TDM'
        IRM = 'irm', 'IRM'
        TEP_SCAN = 'tep', 'TEP-TDM'
        ECHO = 'echo', 'Échographie'
    
    diagnostic = models.ForeignKey(Diagnostic, on_delete=models.CASCADE, related_name='examens_hemato')
    type_examen = models.CharField(max_length=30, choices=TypeExamen.choices)
    date_examen = models.DateField()
    resultat = models.TextField(help_text="Résultat de l'examen")
    interpretation = models.TextField(blank=True)
    fichier_resultat = models.FileField(upload_to='examens_hemato/', null=True, blank=True)
    
    class Meta:
        db_table = 'examens_hematologiques'
        ordering = ['-date_examen']
        verbose_name = 'Examen hématologique'
        verbose_name_plural = 'Examens hématologiques'
    
    def __str__(self):
        return f"{self.get_type_examen_display()} - {self.date_examen}"


# ═══════════════════════════════════════════════════════════════════════════
# BIOLOGIE HÉMATOLOGIQUE DÉTAILLÉE
# ═══════════════════════════════════════════════════════════════════════════

class BiologieHematologique(models.Model):
    """Résultats biologiques détaillés pour hémopathies"""
    
    diagnostic = models.OneToOneField(Diagnostic, on_delete=models.CASCADE, related_name='biologie_hemato')
    
    # ─────────────────────────────────────────────────────────────────────────
    # NFS
    # ─────────────────────────────────────────────────────────────────────────
    hemoglobine = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, help_text="g/dL")
    hematocrite = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, help_text="%")
    leucocytes = models.IntegerField(null=True, blank=True, help_text="/mm³")
    neutrophiles = models.IntegerField(null=True, blank=True, help_text="/mm³")
    lymphocytes = models.IntegerField(null=True, blank=True, help_text="/mm³")
    monocytes = models.IntegerField(null=True, blank=True, help_text="/mm³")
    eosinophiles = models.IntegerField(null=True, blank=True, help_text="/mm³")
    basophiles = models.IntegerField(null=True, blank=True, help_text="/mm³")
    plaquettes = models.IntegerField(null=True, blank=True, help_text="/mm³")
    reticulocytes = models.IntegerField(null=True, blank=True, help_text="/mm³")
    
    # ─────────────────────────────────────────────────────────────────────────
    # Blastes
    # ─────────────────────────────────────────────────────────────────────────
    blastes_sanguin = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="%")
    blastes_medullaire = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="%")
    
    # ─────────────────────────────────────────────────────────────────────────
    # Protéines
    # ─────────────────────────────────────────────────────────────────────────
    proteines_totales = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, help_text="g/L")
    albumine = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, help_text="g/dL")
    beta2_microglobuline = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True, help_text="mg/L")
    pic_monoclonal = models.CharField(max_length=20, blank=True, help_text="Ex: IgG Kappa, IgA Lambda")
    
    # ─────────────────────────────────────────────────────────────────────────
    # Autres marqueurs
    # ─────────────────────────────────────────────────────────────────────────
    ldh = models.IntegerField(null=True, blank=True, help_text="UI/L")
    calcium = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True, help_text="mmol/L")
    creatinine = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, help_text="µmol/L")
    acide_urique = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, help_text="µmol/L")
    
    date_prelevement = models.DateField()
    commentaire = models.TextField(blank=True)
    
    class Meta:
        db_table = 'biologie_hematologique'
        verbose_name = 'Biologie hématologique'
        verbose_name_plural = 'Biologies hématologiques'


# ═══════════════════════════════════════════════════════════════════════════
# IMMUNOPHÉNOTYPAGE
# ═══════════════════════════════════════════════════════════════════════════

class Immunophenotypage(models.Model):
    """Résultats de cytométrie en flux / immunohistochimie"""
    
    class TypePrelevement(models.TextChoices):
        SANG = 'sang', 'Sang périphérique'
        MOELLE = 'moelle', 'Moelle osseuse'
        GANGLION = 'ganglion', 'Ganglion lymphatique'
        AUTRE = 'autre', 'Autre'
    
    diagnostic = models.ForeignKey(Diagnostic, on_delete=models.CASCADE, related_name='immunophenotypages')
    type_prelevement = models.CharField(max_length=20, choices=TypePrelevement.choices)
    date_analyse = models.DateField()
    
    # Résultats sous forme JSON ou texte
    marqueurs_positifs = models.JSONField(
        default=list,
        help_text="Liste des marqueurs positifs, ex: ['CD19', 'CD20', 'CD5']"
    )
    marqueurs_negatifs = models.JSONField(
        default=list,
        help_text="Liste des marqueurs négatifs"
    )
    
    # Résumé textuel
    interpretation = models.TextField(help_text="Ex: Profil compatible avec LLC : CD19+, CD5+, CD23+")
    
    class Meta:
        db_table = 'immunophenotypages'
        ordering = ['-date_analyse']
        verbose_name = 'Immunophénotypage'
        verbose_name_plural = 'Immunophénotypages'


# ═══════════════════════════════════════════════════════════════════════════
# CYTOGÉNÉTIQUE & BIOLOGIE MOLÉCULAIRE
# ═══════════════════════════════════════════════════════════════════════════

class CytogenetiqueMoleculaire(models.Model):
    """Anomalies chromosomiques et mutations"""
    
    class TypeAnalyse(models.TextChoices):
        CARYOTYPE = 'caryotype', 'Caryotype standard'
        FISH = 'fish', 'FISH'
        PCR = 'pcr', 'PCR'
        NGS = 'ngs', 'NGS (Séquençage)'
    
    diagnostic = models.ForeignKey(Diagnostic, on_delete=models.CASCADE, related_name='cytogenetique')
    type_analyse = models.CharField(max_length=20, choices=TypeAnalyse.choices)
    date_analyse = models.DateField()
    
    # Anomalies détectées (JSON)
    anomalies = models.JSONField(
        default=list,
        help_text="Ex: ['t(9;22) BCR-ABL1', 'del(17p)', 'Mutation JAK2 V617F']"
    )
    
    # Mutations spécifiques
    mutation_jak2 = models.BooleanField(default=False, help_text="JAK2 V617F")
    mutation_calr = models.BooleanField(default=False, help_text="CALR")
    mutation_mpl = models.BooleanField(default=False, help_text="MPL")
    mutation_flt3 = models.BooleanField(default=False, help_text="FLT3-ITD")
    mutation_npm1 = models.BooleanField(default=False, help_text="NPM1")
    mutation_braf = models.BooleanField(default=False, help_text="BRAF V600E")
    
    # Chromosome Philadelphie
    bcr_abl = models.BooleanField(default=False, help_text="BCR-ABL1 positif (LMC, LAL Ph+)")
    
    compte_rendu = models.TextField(blank=True)
    
    class Meta:
        db_table = 'cytogenetique_moleculaire'
        ordering = ['-date_analyse']
        verbose_name = 'Cytogénétique / Biologie moléculaire'
        verbose_name_plural = 'Cytogénétique / Biologie moléculaire'


# ═══════════════════════════════════════════════════════════════════════════
# SCORES PRONOSTIQUES
# ═══════════════════════════════════════════════════════════════════════════

class ScorePronostique(models.Model):
    """Scores pronostiques spécifiques aux hémopathies"""
    
    class TypeScore(models.TextChoices):
        # Myélome
        ISS = 'iss', 'ISS (Myélome)'
        R_ISS = 'r_iss', 'R-ISS (Myélome révisé)'
        
        # LLC
        BINET = 'binet', 'Binet (LLC)'
        RAI = 'rai', 'Rai (LLC)'
        
        # SMD
        IPSS = 'ipss', 'IPSS (SMD)'
        IPSS_R = 'ipss_r', 'IPSS-R (SMD révisé)'
        
        # Myélofibrose
        DIPSS = 'dipss', 'DIPSS (Myélofibrose)'
        DIPSS_PLUS = 'dipss_plus', 'DIPSS-plus (Myélofibrose)'
        
        # Lymphomes
        IPI = 'ipi', 'IPI (Lymphomes)'
    
    diagnostic = models.ForeignKey(Diagnostic, on_delete=models.CASCADE, related_name='scores_pronostiques')
    type_score = models.CharField(max_length=20, choices=TypeScore.choices)
    valeur_score = models.CharField(max_length=10, help_text="Ex: I, II, III, Faible, Élevé")
    details = models.TextField(blank=True, help_text="Détails du calcul du score")
    date_calcul = models.DateField()
    
    class Meta:
        db_table = 'scores_pronostiques'
        ordering = ['-date_calcul']
        verbose_name = 'Score pronostique'
        verbose_name_plural = 'Scores pronostiques'


# ═══════════════════════════════════════════════════════════════════════════
# STADES SPÉCIFIQUES HÉMOPATHIES
# ═══════════════════════════════════════════════════════════════════════════

class StadeHemopathie(models.Model):
    """Stades spécifiques pour lymphomes et autres hémopathies"""
    
    class StadeAnnArbor(models.TextChoices):
        I = 'I', 'Stade I'
        II = 'II', 'Stade II'
        III = 'III', 'Stade III'
        IV = 'IV', 'Stade IV'
    
    class SymptomesB(models.TextChoices):
        A = 'A', 'A (Absence de symptômes B)'
        B = 'B', 'B (Présence de symptômes B)'
    
    diagnostic = models.OneToOneField(Diagnostic, on_delete=models.CASCADE, related_name='stade_hemopathie')
    
    # Pour lymphomes
    stade_ann_arbor = models.CharField(max_length=5, choices=StadeAnnArbor.choices, blank=True)
    symptomes_b = models.CharField(max_length=1, choices=SymptomesB.choices, blank=True)
    masse_bulky = models.BooleanField(default=False, help_text="Masse > 10 cm")
    atteinte_extra_ganglionnaire = models.BooleanField(default=False)
    sites_extra_ganglionnaires = models.TextField(blank=True)
    
    # Aires ganglionnaires atteintes
    nombre_aires_atteintes = models.IntegerField(null=True, blank=True)
    
    class Meta:
        db_table = 'stades_hemopathie'
        verbose_name = 'Stade hémopathie'
        verbose_name_plural = 'Stades hémopathies'


# ═══════════════════════════════════════════════════════════════════════════
# TABLES DE RÉFÉRENCE (conservées pour tumeurs solides)
# ═══════════════════════════════════════════════════════════════════════════

class TopographieICD(models.Model):
    """Table ICD-O-3 Topographie (pour tumeurs solides)"""
    code = models.CharField(max_length=10, unique=True)
    libelle = models.CharField(max_length=200)
    
    class Meta:
        db_table = 'topographies_icd'
        ordering = ['code']
        verbose_name = 'Topographie ICD-O-3'
        verbose_name_plural = 'Topographies ICD-O-3'
    
    def __str__(self):
        return f"{self.code} - {self.libelle}"


class MorphologieICD(models.Model):
    """Table ICD-O-3 Morphologie (pour tumeurs solides)"""
    code = models.CharField(max_length=10, unique=True)
    libelle = models.CharField(max_length=200)
    
    class Meta:
        db_table = 'morphologies_icd'
        ordering = ['code']
        verbose_name = 'Morphologie ICD-O-3'
        verbose_name_plural = 'Morphologies ICD-O-3'
    
    def __str__(self):
        return f"{self.code} - {self.libelle}"
