# ═══════════════════════════════════════════════════════════════════════════
# DONNÉES HÉMOPATHIES MALIGNES
# Basé sur : Liste_des_hémopathies_malignes.docx
# ═══════════════════════════════════════════════════════════════════════════

HEMOPATHIES_MALIGNES = {
    # ─────────────────────────────────────────────────────────────────────────
    # 1. LYMPHOMES
    # ─────────────────────────────────────────────────────────────────────────
    "lymphome_non_hodgkinien": {
        "code_icd": "C85.9",
        "nom_fr": "Lymphome non Hodgkinien",
        "nom_ar": "ورم لمفي لاهودجكيني",
        "categorie": "lymphome",
        "examens_diagnostiques": [
            {"nom": "Siège Biopsie", "obligatoire": True, "type": "histologie"},
            {"nom": "Anapath", "obligatoire": True, "type": "histologie"},
            {"nom": "Immunohistochimie", "obligatoire": True, "type": "marqueurs"},
        ],
        "sous_types": [
            "Lymphome diffus à grandes cellules B",
            "Lymphome folliculaire",
            "Lymphome de la zone marginale",
            "Lymphome du manteau",
            "Lymphome de Burkitt",
            "Lymphome T périphérique",
            "Lymphome T anaplasique",
        ],
        "stades_ann_arbor": ["I", "II", "III", "IV"],
        "marqueurs_immunohisto": [
            "CD20", "CD3", "CD5", "CD10", "CD23", "BCL2", "BCL6", "MYC", "Ki67"
        ],
    },
    
    "lymphome_hodgkin": {
        "code_icd": "C81.9",
        "nom_fr": "Lymphome de Hodgkin",
        "nom_ar": "ورم لمفي هودجكيني",
        "categorie": "lymphome",
        "examens_diagnostiques": [
            {"nom": "Siège Biopsie", "obligatoire": True, "type": "histologie"},
            {"nom": "Anapath", "obligatoire": True, "type": "histologie"},
            {"nom": "Immunohistochimie", "obligatoire": True, "type": "marqueurs"},
        ],
        "sous_types": [
            "Sclérose nodulaire",
            "Cellularité mixte",
            "Riche en lymphocytes",
            "Déplétion lymphocytaire",
            "Prédominance lymphocytaire nodulaire",
        ],
        "stades_ann_arbor": ["I", "II", "III", "IV"],
        "marqueurs_immunohisto": [
            "CD15", "CD30", "CD20", "PAX5", "EBV (LMP1)"
        ],
        "cellules_caracteristiques": "Cellules de Reed-Sternberg",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 2. GAMMAPATHIES MONOCLONALES
    # ─────────────────────────────────────────────────────────────────────────
    "myelome_multiple": {
        "code_icd": "C90.0",
        "nom_fr": "Myélome multiple (Maladie de Kahler)",
        "nom_ar": "الورم النخاعي المتعدد",
        "categorie": "gammapathie",
        "examens_diagnostiques": [
            {"nom": "Biopsie ostéomédullaire", "obligatoire": True, "type": "histologie"},
            {"nom": "Myélogramme", "obligatoire": True, "type": "cytologie"},
            {"nom": "Caryotype/FISH médullaire", "obligatoire": True, "type": "genetique"},
            {"nom": "Électrophorèse des protéines", "obligatoire": True, "type": "biologie"},
            {"nom": "Immunofixation sanguine", "obligatoire": True, "type": "biologie"},
            {"nom": "Free Light Chain", "obligatoire": True, "type": "biologie"},
            {"nom": "Calcémie", "obligatoire": True, "type": "biologie"},
            {"nom": "Hémoglobine", "obligatoire": True, "type": "biologie"},
            {"nom": "Clairance rénale", "obligatoire": True, "type": "biologie"},
            {"nom": "Radiologie standard", "obligatoire": False, "type": "imagerie"},
            {"nom": "IRM", "obligatoire": False, "type": "imagerie"},
            {"nom": "TDM low dose", "obligatoire": False, "type": "imagerie"},
        ],
        "criteres_crab": {
            "C": "Hypercalcémie (Calcium > 2.75 mmol/L)",
            "R": "Insuffisance rénale (Créatinine > 177 µmol/L)",
            "A": "Anémie (Hb < 10 g/dL)",
            "B": "Lésions osseuses (Bone lesions)",
        },
        "stades_iss": ["I", "II", "III"],
        "anomalies_cytogenetiques": [
            "del(17p)", "t(4;14)", "t(14;16)", "t(11;14)", "t(6;14)",
            "del(13q)", "Hyperdiploïdie", "Hypodiploïdie"
        ],
    },

    "maladie_waldenstrom": {
        "code_icd": "C88.0",
        "nom_fr": "Maladie de Waldenström",
        "nom_ar": "داء فالدنستروم",
        "categorie": "gammapathie",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Myélogramme", "obligatoire": True, "type": "cytologie"},
            {"nom": "Biopsie ostéomédullaire", "obligatoire": True, "type": "histologie"},
            {"nom": "Électrophorèse des protéines", "obligatoire": True, "type": "biologie"},
            {"nom": "Immunofixation sanguine", "obligatoire": True, "type": "biologie"},
        ],
        "pic_monoclonal": "IgM monoclonale",
        "infiltration_medullaire": "Lymphoplasmocytes",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 3. LEUCÉMIES CHRONIQUES
    # ─────────────────────────────────────────────────────────────────────────
    "leucemie_lymphoide_chronique": {
        "code_icd": "C91.1",
        "nom_fr": "Leucémie Lymphoïde Chronique (LLC)",
        "nom_ar": "ابيضاض الدم اللمفاوي المزمن",
        "categorie": "leucemie_chronique",
        "examens_diagnostiques": [
            {"nom": "Taux de lymphocytes", "obligatoire": True, "type": "biologie"},
            {"nom": "Frottis de sang", "obligatoire": True, "type": "cytologie"},
            {"nom": "Cytométrie en flux", "obligatoire": True, "type": "immunophenotypage"},
        ],
        "critere_diagnostique": "Lymphocytes ≥ 5000/mm³ pendant > 3 mois",
        "immunophenotype": "CD5+, CD19+, CD23+, CD20 faible",
        "stades_binet": ["A", "B", "C"],
        "stades_rai": ["0", "I", "II", "III", "IV"],
        "mutations_pronostiques": ["IGHV", "del(17p)", "TP53", "del(11q)", "del(13q)"],
    },

    "leucemie_myeloide_chronique": {
        "code_icd": "C92.1",
        "nom_fr": "Leucémie Myéloïde Chronique (LMC)",
        "nom_ar": "ابيضاض الدم النقوي المزمن",
        "categorie": "leucemie_chronique",
        "examens_diagnostiques": [
            {"nom": "Taux de Globules blancs", "obligatoire": True, "type": "biologie"},
            {"nom": "Frottis de sang", "obligatoire": True, "type": "cytologie"},
            {"nom": "Cytogénétique médullaire", "obligatoire": True, "type": "genetique"},
            {"nom": "FISH médullaire", "obligatoire": True, "type": "genetique"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
        ],
        "translocation": "t(9;22) - Chromosome Philadelphie",
        "gene_fusion": "BCR-ABL1",
        "phases": ["Chronique", "Accélération", "Crise blastique"],
        "traitement_cible": "Inhibiteurs de tyrosine kinase (Imatinib, Dasatinib, Nilotinib)",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 4. LEUCÉMIES AIGUËS
    # ─────────────────────────────────────────────────────────────────────────
    "leucemie_aigue_myeloide": {
        "code_icd": "C92.0",
        "nom_fr": "Leucémie Aiguë Myéloïde (LAM)",
        "nom_ar": "ابيضاض الدم النقوي الحاد",
        "categorie": "leucemie_aigue",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Frottis de sang", "obligatoire": True, "type": "cytologie"},
            {"nom": "Myélogramme", "obligatoire": True, "type": "cytologie"},
            {"nom": "Cytochimie médullaire", "obligatoire": True, "type": "cytologie"},
            {"nom": "Cytométrie en Flux", "obligatoire": True, "type": "immunophenotypage"},
            {"nom": "Caryotype médullaire", "obligatoire": True, "type": "genetique"},
            {"nom": "FISH médullaire", "obligatoire": True, "type": "genetique"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
        ],
        "critere_diagnostique": "≥ 20% de blastes médullaires",
        "classification_oms": [
            "LAM avec anomalies génétiques récurrentes",
            "LAM avec modifications liées aux myélodysplasies",
            "LAM secondaire",
            "LAM non spécifiée ailleurs",
        ],
        "sous_types_fab": [
            "M0 - Indifférenciée",
            "M1 - Sans maturation",
            "M2 - Avec maturation",
            "M3 - Promyélocytaire (LAM3)",
            "M4 - Myélomonocytaire",
            "M5 - Monoblastique/Monocytaire",
            "M6 - Érythroleucémie",
            "M7 - Mégacaryoblastique",
        ],
        "mutations_pronostiques": [
            "NPM1", "FLT3-ITD", "CEBPA", "IDH1/2", "TP53", "RUNX1", "ASXL1"
        ],
        "anomalies_cytogenetiques": [
            "t(8;21)", "t(15;17)", "inv(16)", "t(9;11)", "del(5q)", "del(7q)", "-7", "-5"
        ],
    },

    "leucemie_aigue_lymphoide": {
        "code_icd": "C91.0",
        "nom_fr": "Leucémie Aiguë Lymphoïde (LAL)",
        "nom_ar": "ابيضاض الدم اللمفاوي الحاد",
        "categorie": "leucemie_aigue",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Frottis de sang", "obligatoire": True, "type": "cytologie"},
            {"nom": "Myélogramme", "obligatoire": True, "type": "cytologie"},
            {"nom": "Cytochimie médullaire", "obligatoire": True, "type": "cytologie"},
            {"nom": "Cytométrie en Flux", "obligatoire": True, "type": "immunophenotypage"},
            {"nom": "Caryotype médullaire", "obligatoire": True, "type": "genetique"},
            {"nom": "FISH médullaire", "obligatoire": True, "type": "genetique"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
        ],
        "critere_diagnostique": "≥ 20% de blastes médullaires (lymphoblastes)",
        "lignees": ["LAL-B", "LAL-T"],
        "immunophenotype_b": "CD19+, CD10+/-, CD20+/-",
        "immunophenotype_t": "CD3+, CD7+, CD5+, CD2+",
        "anomalies_cytogenetiques": [
            "t(9;22) BCR-ABL1 (Ph+)",
            "t(12;21) ETV6-RUNX1",
            "t(1;19) TCF3-PBX1",
            "t(v;11q23) KMT2A",
            "Hyperdiploïdie > 50 chromosomes",
            "Hypodiploïdie < 44 chromosomes",
        ],
        "facteurs_pronostiques": [
            "Âge", "Leucocytes initial", "Immunophénotype", "Cytogénétique",
            "Réponse au traitement J8", "Maladie résiduelle (MRD)"
        ],
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 5. SYNDROMES MYÉLOPROLIFÉRATIFS
    # ─────────────────────────────────────────────────────────────────────────
    "polyglobulie_vaquez": {
        "code_icd": "D45",
        "nom_fr": "Polyglobulie de Vaquez (Polycythemia Vera)",
        "nom_ar": "كثرة الحمر الحقيقية",
        "categorie": "syndrome_myeloproliferatif",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Biopsie ostéomédullaire", "obligatoire": True, "type": "histologie"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
            {"nom": "Dosage d'EPO", "obligatoire": True, "type": "biologie"},
        ],
        "criteres_diagnostiques": {
            "majeur_1": "Hb > 16.5 g/dL (H) ou > 16 g/dL (F) OU Hématocrite > 49% (H) ou > 48% (F)",
            "majeur_2": "BOM avec prolifération des 3 lignées",
            "majeur_3": "Mutation JAK2 V617F ou JAK2 exon 12",
            "mineur": "EPO sérique basse",
        },
        "mutation_jak2": "JAK2 V617F (95% des cas)",
        "complications": ["Thrombose", "Hémorragie", "Transformation en myélofibrose", "Évolution en LAM"],
    },

    "thrombocytemie_essentielle": {
        "code_icd": "D47.3",
        "nom_fr": "Thrombocytémie Essentielle",
        "nom_ar": "كثرة الصفيحات الأساسية",
        "categorie": "syndrome_myeloproliferatif",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Biopsie ostéomédullaire", "obligatoire": True, "type": "histologie"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
        ],
        "critere_diagnostique": "Plaquettes ≥ 450 000/mm³",
        "mutations": ["JAK2 V617F (50-60%)", "CALR (20-25%)", "MPL (3-5%)", "Triple négatif (10-15%)"],
        "complications": ["Thrombose", "Hémorragie", "Transformation en myélofibrose"],
    },

    "myelofibrose_primitive": {
        "code_icd": "D47.1",
        "nom_fr": "Myélofibrose Primitive",
        "nom_ar": "التليف النقوي الأولي",
        "categorie": "syndrome_myeloproliferatif",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Biopsie ostéomédullaire", "obligatoire": True, "type": "histologie"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
        ],
        "criteres_diagnostiques": {
            "fibrose_medullaire": "Grade 2-3",
            "mutations_driver": "JAK2, CALR, ou MPL",
            "splenomagalie": "Présente",
            "anemie": "Non expliquée par autre cause",
        },
        "mutations": ["JAK2 V617F (50-60%)", "CALR (20-25%)", "MPL (5-10%)"],
        "scores_pronostiques": ["IPSS", "DIPSS", "DIPSS-plus", "MIPSS70"],
    },

    "syndrome_myeloproliferatif_inclassable": {
        "code_icd": "D47.1",
        "nom_fr": "Syndrome Myéloprolifératif Inclassable",
        "nom_ar": "متلازمة تكاثر نقوي غير قابلة للتصنيف",
        "categorie": "syndrome_myeloproliferatif",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Biopsie ostéomédullaire", "obligatoire": True, "type": "histologie"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
        ],
        "definition": "Ne répond pas aux critères des autres SMP",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 6. SYNDROMES MYÉLODYSPLASIQUES
    # ─────────────────────────────────────────────────────────────────────────
    "syndromes_myelodysplasiques": {
        "code_icd": "D46.9",
        "nom_fr": "Syndromes Myélodysplasiques (SMD)",
        "nom_ar": "المتلازمات خلل التنسج النقوي",
        "categorie": "myelodysplasie",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Myélogramme", "obligatoire": True, "type": "cytologie"},
            {"nom": "Coloration de Perls", "obligatoire": True, "type": "cytologie"},
            {"nom": "Caryotype médullaire", "obligatoire": True, "type": "genetique"},
        ],
        "signes_dysplasie": [
            "Dysérythropoïèse", "Dysgranulopoïèse", "Dysmégacaryopoïèse"
        ],
        "classification_oms": [
            "SMD avec dysplasie unilignée",
            "SMD avec dysplasie multilignée",
            "SMD avec sidéroblastes en couronne",
            "SMD avec excès de blastes (SMD-EB-1 et SMD-EB-2)",
            "SMD avec del(5q) isolée",
            "SMD inclassable",
        ],
        "scores_pronostiques": {
            "IPSS": ["Très faible", "Faible", "Intermédiaire", "Élevé", "Très élevé"],
            "IPSS-R": ["Très faible", "Faible", "Intermédiaire", "Élevé", "Très élevé"],
        },
        "risque_transformation": "Évolution en LAM (30% des cas)",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 7. AUTRES HÉMOPATHIES
    # ─────────────────────────────────────────────────────────────────────────
    "leucemie_tricholeucocytes": {
        "code_icd": "C91.4",
        "nom_fr": "Leucémie à Tricholeucocytes (Hairy Cell Leukemia)",
        "nom_ar": "ابيضاض الدم ذو الخلايا الشعرية",
        "categorie": "leucemie_chronique",
        "examens_diagnostiques": [
            {"nom": "NFS", "obligatoire": True, "type": "biologie"},
            {"nom": "Frottis de sang", "obligatoire": True, "type": "cytologie"},
            {"nom": "Cytométrie en flux", "obligatoire": True, "type": "immunophenotypage"},
            {"nom": "Biopsie ostéomédullaire", "obligatoire": True, "type": "histologie"},
            {"nom": "Biologie moléculaire", "obligatoire": True, "type": "genetique"},
        ],
        "caracteristiques": {
            "cellules": "Lymphocytes avec prolongements cytoplasmiques",
            "immunophenotype": "CD19+, CD20+, CD11c+, CD25+, CD103+",
            "mutation": "BRAF V600E (quasi-constant)",
        },
        "cytopenies": ["Neutropénie", "Anémie", "Thrombopénie"],
        "traitement": "Cladribine, Pentostatine",
    },
}


# ═══════════════════════════════════════════════════════════════════════════
# EXAMENS BIOLOGIQUES PAR CATÉGORIE
# ═══════════════════════════════════════════════════════════════════════════

EXAMENS_HEMATOLOGIQUES = {
    "biologie_standard": [
        {"nom": "NFS (Numération Formule Sanguine)", "abreviation": "NFS"},
        {"nom": "Frottis de sang périphérique", "abreviation": "FSP"},
        {"nom": "VS (Vitesse de sédimentation)", "abreviation": "VS"},
        {"nom": "CRP (Protéine C réactive)", "abreviation": "CRP"},
        {"nom": "LDH (Lactate déshydrogénase)", "abreviation": "LDH"},
        {"nom": "Haptoglobine", "abreviation": ""},
        {"nom": "Bilirubine totale et conjuguée", "abreviation": ""},
        {"nom": "Réticulocytes", "abreviation": ""},
    ],
    
    "biologie_medullaire": [
        {"nom": "Myélogramme", "description": "Ponction médullaire + cytologie"},
        {"nom": "Biopsie ostéomédullaire (BOM)", "description": "Analyse histologique de la moelle"},
        {"nom": "Cytochimie médullaire", "description": "Colorations spéciales (MPO, PAS, Estérase)"},
        {"nom": "Coloration de Perls", "description": "Détection fer intracellulaire"},
    ],
    
    "immunophenotypage": [
        {"nom": "Cytométrie en flux sanguine", "cible": "Lymphocytes, blastes circulants"},
        {"nom": "Cytométrie en flux médullaire", "cible": "Cellules médullaires"},
        {"nom": "Immunohistochimie (IHC)", "cible": "Biopsie ganglionnaire, BOM"},
    ],
    
    "cytogenetique_moleculaire": [
        {"nom": "Caryotype médullaire", "technique": "Analyse chromosomique standard"},
        {"nom": "FISH (Fluorescence In Situ Hybridization)", "cible": "Anomalies spécifiques"},
        {"nom": "PCR quantitative", "cible": "BCR-ABL1, PML-RARA, mutations"},
        {"nom": "NGS (Séquençage nouvelle génération)", "cible": "Panel de mutations"},
        {"nom": "Biologie moléculaire", "cible": "Mutations JAK2, CALR, MPL, FLT3, NPM1, etc."},
    ],
    
    "proteines_seriques": [
        {"nom": "Électrophorèse des protéines sériques", "abreviation": "EPS"},
        {"nom": "Immunofixation sanguine", "abreviation": "IF"},
        {"nom": "Dosage des immunoglobulines", "types": "IgG, IgA, IgM"},
        {"nom": "Free Light Chain (chaînes légères libres)", "ratio": "Kappa/Lambda"},
        {"nom": "β2-microglobuline", "abreviation": "β2m"},
    ],
    
    "autres_marqueurs": [
        {"nom": "Érythropoïétine (EPO)", "pathologie": "Polyglobulie"},
        {"nom": "Acide urique", "contexte": "Syndrome de lyse tumorale"},
        {"nom": "Calcémie", "contexte": "Myélome"},
        {"nom": "Créatininémie + Clairance", "contexte": "Insuffisance rénale"},
        {"nom": "Albuminémie", "contexte": "Score pronostique"},
    ],
    
    "imagerie": [
        {"nom": "Radiographie standard (squelette)", "indication": "Myélome"},
        {"nom": "TDM low dose corps entier", "indication": "Myélome"},
        {"nom": "IRM corps entier", "indication": "Myélome, myélofibrose"},
        {"nom": "TEP-TDM au FDG", "indication": "Lymphomes"},
        {"nom": "Échographie abdominale", "cible": "Splénomégalie, adénopathies"},
        {"nom": "TDM thoraco-abdomino-pelvien", "indication": "Bilan d'extension"},
    ],
}


# ═══════════════════════════════════════════════════════════════════════════
# MARQUEURS IMMUNOPHÉNOTYPIQUES
# ═══════════════════════════════════════════════════════════════════════════

MARQUEURS_IMMUNOPHENOTYPIQUES = {
    "marqueurs_b": {
        "panB": ["CD19", "CD20", "CD22", "CD79a"],
        "maturation": ["CD10", "CD23", "CD38"],
        "activation": ["CD25", "CD30"],
        "autres": ["CD5", "FMC7", "SmIg (Immunoglobulines de surface)"],
    },
    
    "marqueurs_t": {
        "panT": ["CD2", "CD3", "CD5", "CD7"],
        "sous_populations": ["CD4", "CD8"],
        "activation": ["CD25", "CD30", "HLA-DR"],
    },
    
    "marqueurs_myeloïdes": {
        "granulocytes": ["CD13", "CD33", "MPO"],
        "monocytes": ["CD14", "CD64", "CD11b", "CD11c"],
        "megacaryocytes": ["CD41", "CD42", "CD61"],
    },
    
    "marqueurs_blastes": {
        "immaturite": ["CD34", "CD117 (c-Kit)", "HLA-DR", "TdT"],
        "proliferation": ["Ki67"],
    },
    
    "marqueurs_lymphomes": {
        "lymphome_b": ["CD20", "BCL2", "BCL6", "MYC", "Cycline D1"],
        "hodgkin": ["CD15", "CD30", "PAX5"],
    },
}


# ═══════════════════════════════════════════════════════════════════════════
# SCORES PRONOSTIQUES
# ═══════════════════════════════════════════════════════════════════════════

SCORES_PRONOSTIQUES = {
    "myelome": {
        "ISS": {
            "nom": "International Staging System",
            "stades": {
                "I": "β2m < 3.5 mg/L ET Albumine ≥ 3.5 g/dL",
                "II": "Ni stade I ni stade III",
                "III": "β2m ≥ 5.5 mg/L",
            },
        },
        "R-ISS": {
            "nom": "Revised ISS",
            "criteres": "ISS + LDH + Cytogénétique (del17p, t(4;14), t(14;16))",
        },
    },
    
    "llc": {
        "Binet": {
            "A": "< 3 aires lymphoïdes atteintes",
            "B": "≥ 3 aires lymphoïdes atteintes",
            "C": "Hb < 10 g/dL ou Plaquettes < 100 000/mm³",
        },
        "Rai": {
            "0": "Lymphocytose isolée",
            "I": "Lymphocytose + adénopathies",
            "II": "Lymphocytose + splénomégalie/hépatomégalie",
            "III": "Lymphocytose + anémie (Hb < 11 g/dL)",
            "IV": "Lymphocytose + thrombopénie (< 100 000/mm³)",
        },
    },
    
    "smd": {
        "IPSS": {
            "parametres": ["% blastes médullaires", "Caryotype", "Nombre de cytopénies"],
            "categories": ["Très faible", "Faible", "Intermédiaire", "Élevé", "Très élevé"],
        },
    },
    
    "myelofibrose": {
        "DIPSS": {
            "facteurs": ["Âge > 65 ans", "Leucocytes > 25 000/mm³", "Hb < 10 g/dL", "Blastes ≥ 1%", "Symptômes constitutionnels"],
            "risques": ["Faible (0)", "Intermédiaire-1 (1-2)", "Intermédiaire-2 (3-4)", "Élevé (5-6)"],
        },
    },
}


if __name__ == "__main__":
    # Affichage de résumé
    print("=" * 80)
    print("HÉMOPATHIES MALIGNES - RÉSUMÉ")
    print("=" * 80)
    print(f"Nombre total d'hémopathies : {len(HEMOPATHIES_MALIGNES)}")
    print()
    
    categories = {}
    for key, value in HEMOPATHIES_MALIGNES.items():
        cat = value.get("categorie", "autre")
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(value["nom_fr"])
    
    for cat, maladies in categories.items():
        print(f"\n{cat.upper().replace('_', ' ')} ({len(maladies)}) :")
        for maladie in maladies:
            print(f"  • {maladie}")
    
    print("\n" + "=" * 80)
    print(f"Examens biologiques disponibles : {sum(len(v) for v in EXAMENS_HEMATOLOGIQUES.values())}")
    print(f"Marqueurs immunophénotypiques : {sum(len(v) for v in MARQUEURS_IMMUNOPHENOTYPIQUES.values())}")
    print("=" * 80)
