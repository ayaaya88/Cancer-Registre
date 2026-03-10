"""
Serializers pour les hémopathies malignes
"""
from rest_framework import serializers
from .models import (
    Diagnostic,
    ExamenHematologique,
    BiologieHematologique,
    Immunophenotypage,
    CytogenetiqueMoleculaire,
    ScorePronostique,
    StadeHemopathie,
)


class ExamenHematologiqueSerializer(serializers.ModelSerializer):
    type_examen_label = serializers.CharField(source='get_type_examen_display', read_only=True)
    
    class Meta:
        model = ExamenHematologique
        fields = '__all__'
        read_only_fields = ['diagnostic']


class BiologieHematologiqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = BiologieHematologique
        fields = '__all__'
        read_only_fields = ['diagnostic']


class ImmunophenotypageSerializer(serializers.ModelSerializer):
    type_prelevement_label = serializers.CharField(source='get_type_prelevement_display', read_only=True)
    
    class Meta:
        model = Immunophenotypage
        fields = '__all__'
        read_only_fields = ['diagnostic']


class CytogenetiqueMoleculaireSerializer(serializers.ModelSerializer):
    type_analyse_label = serializers.CharField(source='get_type_analyse_display', read_only=True)
    
    class Meta:
        model = CytogenetiqueMoleculaire
        fields = '__all__'
        read_only_fields = ['diagnostic']


class ScorePronostiqueSerializer(serializers.ModelSerializer):
    type_score_label = serializers.CharField(source='get_type_score_display', read_only=True)
    
    class Meta:
        model = ScorePronostique
        fields = '__all__'
        read_only_fields = ['diagnostic']


class StadeHemopathieSerializer(serializers.ModelSerializer):
    stade_label = serializers.CharField(source='get_stade_ann_arbor_display', read_only=True)
    symptomes_label = serializers.CharField(source='get_symptomes_b_display', read_only=True)
    
    class Meta:
        model = StadeHemopathie
        fields = '__all__'
        read_only_fields = ['diagnostic']


class DiagnosticHemopathieDetailSerializer(serializers.ModelSerializer):
    """Serializer détaillé pour diagnostic hématologique avec relations"""
    
    type_hemopathie_label = serializers.CharField(source='get_type_hemopathie_display', read_only=True)
    categorie_label = serializers.CharField(source='get_categorie_cancer_display', read_only=True)
    
    examens_hemato = ExamenHematologiqueSerializer(many=True, read_only=True)
    biologie_hemato = BiologieHematologiqueSerializer(read_only=True)
    immunophenotypages = ImmunophenotypageSerializer(many=True, read_only=True)
    cytogenetique = CytogenetiqueMoleculaireSerializer(many=True, read_only=True)
    scores_pronostiques = ScorePronostiqueSerializer(many=True, read_only=True)
    stade_hemopathie = StadeHemopathieSerializer(read_only=True)
    
    patient_nom = serializers.CharField(source='patient.get_full_name', read_only=True)
    patient_numero = serializers.CharField(source='patient.registration_number', read_only=True)
    
    class Meta:
        model = Diagnostic
        fields = '__all__'
        read_only_fields = ['date_creation', 'date_modification', 'cree_par']


class DiagnosticHemopathieCreateSerializer(serializers.ModelSerializer):
    """Serializer pour création diagnostic hématologique avec nested objects"""
    
    # Nested serializers optionnels
    biologie_hemato = BiologieHematologiqueSerializer(required=False)
    immunophenotypages = ImmunophenotypageSerializer(many=True, required=False)
    cytogenetique = CytogenetiqueMoleculaireSerializer(many=True, required=False)
    scores_pronostiques = ScorePronostiqueSerializer(many=True, required=False)
    stade_hemopathie = StadeHemopathieSerializer(required=False)
    examens_hemato = ExamenHematologiqueSerializer(many=True, required=False)
    
    class Meta:
        model = Diagnostic
        exclude = ['cree_par', 'date_creation', 'date_modification']
    
    def create(self, validated_data):
        # Extraire les données nested
        biologie_data = validated_data.pop('biologie_hemato', None)
        immunopheno_data = validated_data.pop('immunophenotypages', [])
        cytogen_data = validated_data.pop('cytogenetique', [])
        scores_data = validated_data.pop('scores_pronostiques', [])
        stade_data = validated_data.pop('stade_hemopathie', None)
        examens_data = validated_data.pop('examens_hemato', [])
        
        # Créer le diagnostic
        if self.context.get('request'):
            validated_data['cree_par'] = self.context['request'].user
        
        diagnostic = Diagnostic.objects.create(**validated_data)
        
        # Créer les objets liés
        if biologie_data:
            BiologieHematologique.objects.create(diagnostic=diagnostic, **biologie_data)
        
        for immuno in immunopheno_data:
            Immunophenotypage.objects.create(diagnostic=diagnostic, **immuno)
        
        for cyto in cytogen_data:
            CytogenetiqueMoleculaire.objects.create(diagnostic=diagnostic, **cyto)
        
        for score in scores_data:
            ScorePronostique.objects.create(diagnostic=diagnostic, **score)
        
        if stade_data:
            StadeHemopathie.objects.create(diagnostic=diagnostic, **stade_data)
        
        for examen in examens_data:
            ExamenHematologique.objects.create(diagnostic=diagnostic, **examen)
        
        return diagnostic
    
    def update(self, instance, validated_data):
        # Extraire nested data
        biologie_data = validated_data.pop('biologie_hemato', None)
        immunopheno_data = validated_data.pop('immunophenotypages', None)
        cytogen_data = validated_data.pop('cytogenetique', None)
        scores_data = validated_data.pop('scores_pronostiques', None)
        stade_data = validated_data.pop('stade_hemopathie', None)
        examens_data = validated_data.pop('examens_hemato', None)
        
        # Mettre à jour le diagnostic
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Mettre à jour biologie
        if biologie_data is not None:
            BiologieHematologique.objects.update_or_create(
                diagnostic=instance,
                defaults=biologie_data
            )
        
        # Mettre à jour immunophénotypage
        if immunopheno_data is not None:
            instance.immunophenotypages.all().delete()
            for immuno in immunopheno_data:
                Immunophenotypage.objects.create(diagnostic=instance, **immuno)
        
        # Mettre à jour cytogénétique
        if cytogen_data is not None:
            instance.cytogenetique.all().delete()
            for cyto in cytogen_data:
                CytogenetiqueMoleculaire.objects.create(diagnostic=instance, **cyto)
        
        # Mettre à jour scores
        if scores_data is not None:
            instance.scores_pronostiques.all().delete()
            for score in scores_data:
                ScorePronostique.objects.create(diagnostic=instance, **score)
        
        # Mettre à jour stade
        if stade_data is not None:
            StadeHemopathie.objects.update_or_create(
                diagnostic=instance,
                defaults=stade_data
            )
        
        # Mettre à jour examens
        if examens_data is not None:
            instance.examens_hemato.all().delete()
            for examen in examens_data:
                ExamenHematologique.objects.create(diagnostic=instance, **examen)
        
        return instance
