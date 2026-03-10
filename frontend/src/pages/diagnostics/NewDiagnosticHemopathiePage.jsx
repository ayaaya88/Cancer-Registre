import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import toast from 'react-hot-toast';

export default function NewDiagnosticHemopathiePage() {
  const navigate = useNavigate();
  const [currentStep, setCurrentStep] = useState(1);
  const [loading, setLoading] = useState(false);

  const [form, setForm] = useState({
    // Étape 1 : Identification
    patient: '',
    etablissement_diagnostic: '',
    date_diagnostic: new Date().toISOString().split('T')[0],
    date_premier_symptome: '',
    type_diagnostic: 'initial',
    categorie_cancer: 'liquide', // Toujours liquide pour hémopathies
    
    // Étape 2 : Type d'hémopathie
    type_hemopathie: '',
    
    // Étape 3 : Examens biologiques
    examens: [],
    nfs: {
      hemoglobine: '',
      leucocytes: '',
      lymphocytes: '',
      neutrophiles: '',
      plaquettes: '',
      blastes_sanguin: '',
    },
    
    // Étape 4 : Immunophénotypage
    immunophenotypage: {
      marqueurs_positifs: [],
      marqueurs_negatifs: [],
      interpretation: '',
    },
    
    // Étape 5 : Cytogénétique
    cytogenetique: {
      anomalies: [],
      mutation_jak2: false,
      mutation_calr: false,
      mutation_flt3: false,
      mutation_npm1: false,
      bcr_abl: false,
    },
    
    // Étape 6 : Stade & Score
    stade_ann_arbor: '',
    symptomes_b: '',
    score_pronostique_type: '',
    score_pronostique_valeur: '',
    
    observations: '',
  });

  const HEMOPATHIES = {
    lymphomes: [
      { value: 'lymphome_non_hodgkinien', label: 'Lymphome non Hodgkinien', icon: '🔴', examens: ['Siège Biopsie', 'Anapath', 'Immunohistochimie'] },
      { value: 'lymphome_hodgkin', label: 'Lymphome de Hodgkin', icon: '🔵', examens: ['Siège Biopsie', 'Anapath', 'Immunohistochimie'] },
    ],
    gammapathies: [
      { value: 'myelome_multiple', label: 'Myélome multiple (Maladie de Kahler)', icon: '🟡', examens: ['BOM', 'Myélogramme', 'EPS', 'Immunofixation'] },
      { value: 'maladie_waldenstrom', label: 'Maladie de Waldenström', icon: '🟠', examens: ['NFS', 'Myélogramme', 'BOM', 'EPS'] },
    ],
    leucemies_chroniques: [
      { value: 'leucemie_lymphoide_chronique', label: 'Leucémie Lymphoïde Chronique (LLC)', icon: '🟢', examens: ['Lymphocytes', 'Frottis', 'Cytométrie'] },
      { value: 'leucemie_myeloide_chronique', label: 'Leucémie Myéloïde Chronique (LMC)', icon: '🟣', examens: ['NFS', 'Cytogénétique', 'BCR-ABL1'] },
    ],
    leucemies_aigues: [
      { value: 'leucemie_aigue_myeloide', label: 'Leucémie Aiguë Myéloïde (LAM)', icon: '🔴', examens: ['NFS', 'Myélogramme', 'Cytométrie', 'Caryotype'] },
      { value: 'leucemie_aigue_lymphoide', label: 'Leucémie Aiguë Lymphoïde (LAL)', icon: '🔵', examens: ['NFS', 'Myélogramme', 'Cytométrie', 'Caryotype'] },
    ],
    smp: [
      { value: 'polyglobulie_vaquez', label: 'Polyglobulie de Vaquez', icon: '🟤', examens: ['NFS', 'BOM', 'JAK2', 'EPO'] },
      { value: 'thrombocytemie_essentielle', label: 'Thrombocytémie Essentielle', icon: '🟡', examens: ['NFS', 'BOM', 'JAK2/CALR/MPL'] },
      { value: 'myelofibrose_primitive', label: 'Myélofibrose Primitive', icon: '🟠', examens: ['NFS', 'BOM', 'Mutations'] },
      { value: 'smp_inclassable', label: 'SMP Inclassable', icon: '⚪', examens: ['NFS', 'BOM', 'Mutations'] },
    ],
    autres: [
      { value: 'syndromes_myelodysplasiques', label: 'Syndromes Myélodysplasiques (SMD)', icon: '🟣', examens: ['NFS', 'Myélogramme', 'Perls', 'Caryotype'] },
      { value: 'leucemie_tricholeucocytes', label: 'Leucémie à Tricholeucocytes', icon: '🟢', examens: ['NFS', 'Frottis', 'Cytométrie', 'BOM'] },
    ],
  };

  const MARQUEURS = {
    panB: ['CD19', 'CD20', 'CD22', 'CD79a'],
    panT: ['CD2', 'CD3', 'CD5', 'CD7'],
    maturation: ['CD10', 'CD23', 'CD38'],
    myeloides: ['CD13', 'CD33', 'MPO', 'CD14', 'CD64'],
    blastes: ['CD34', 'CD117', 'HLA-DR', 'TdT'],
    lymphomes: ['CD15', 'CD30', 'BCL2', 'BCL6', 'MYC', 'Ki67'],
  };

  const MUTATIONS = [
    { name: 'mutation_jak2', label: 'JAK2 V617F', pathologies: ['Polyglobulie', 'Thrombocytémie', 'Myélofibrose'] },
    { name: 'mutation_calr', label: 'CALR', pathologies: ['Thrombocytémie', 'Myélofibrose'] },
    { name: 'mutation_mpl', label: 'MPL', pathologies: ['Thrombocytémie', 'Myélofibrose'] },
    { name: 'mutation_flt3', label: 'FLT3-ITD', pathologies: ['LAM'] },
    { name: 'mutation_npm1', label: 'NPM1', pathologies: ['LAM'] },
    { name: 'mutation_braf', label: 'BRAF V600E', pathologies: ['Tricholeucocytes'] },
    { name: 'bcr_abl', label: 'BCR-ABL1 (t(9;22))', pathologies: ['LMC', 'LAL Ph+'] },
  ];

  const allHemopathies = Object.values(HEMOPATHIES).flat();
  const selectedHemopathie = allHemopathies.find(h => h.value === form.type_hemopathie);

  const handleChange = (field, value) => {
    setForm({ ...form, [field]: value });
  };

  const handleNFSChange = (field, value) => {
    setForm({ ...form, nfs: { ...form.nfs, [field]: value } });
  };

  const toggleMarqueur = (marqueur, isPositif) => {
    const field = isPositif ? 'marqueurs_positifs' : 'marqueurs_negatifs';
    const oppositeField = isPositif ? 'marqueurs_negatifs' : 'marqueurs_positifs';
    
    let newList = [...form.immunophenotypage[field]];
    let oppositeList = [...form.immunophenotypage[oppositeField]];
    
    if (newList.includes(marqueur)) {
      newList = newList.filter(m => m !== marqueur);
    } else {
      newList.push(marqueur);
      oppositeList = oppositeList.filter(m => m !== marqueur);
    }
    
    setForm({
      ...form,
      immunophenotypage: {
        ...form.immunophenotypage,
        [field]: newList,
        [oppositeField]: oppositeList,
      }
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const response = await fetch('/api/diagnostics/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      });

      if (response.ok) {
        toast.success('Diagnostic hématologique enregistré avec succès');
        navigate('/diagnostics');
      } else {
        toast.error('Erreur lors de l\'enregistrement');
      }
    } catch (error) {
      toast.error('Erreur réseau');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ minHeight: '100vh', background: '#0a0f1e', color: '#fff' }}>
      {/* Header */}
      <div style={{
        background: 'rgba(155,138,251,0.1)',
        borderBottom: '1px solid rgba(155,138,251,0.3)',
        padding: '24px',
      }}>
        <div style={{ maxWidth: 1200, margin: '0 auto' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginBottom: 20 }}>
            <div style={{ fontSize: 48 }}>🩸</div>
            <div>
              <h1 style={{ fontSize: 28, fontWeight: 800, margin: 0, color: '#9b8afb' }}>
                Nouveau Diagnostic Hématologique
              </h1>
              <p style={{ fontSize: 14, color: '#9ca3af', margin: '4px 0 0 0' }}>
                Hémopathies malignes (cancers liquides)
              </p>
            </div>
          </div>

          {/* Stepper */}
          <div style={{ display: 'flex', gap: 8 }}>
            {[1, 2, 3, 4, 5, 6].map(step => (
              <div
                key={step}
                style={{
                  flex: 1,
                  height: 4,
                  background: step <= currentStep ? '#9b8afb' : 'rgba(255,255,255,0.1)',
                  borderRadius: 2,
                  transition: 'all 0.3s',
                }}
              />
            ))}
          </div>
        </div>
      </div>

      {/* Formulaire */}
      <form onSubmit={handleSubmit} style={{ maxWidth: 1200, margin: '0 auto', padding: '32px 24px' }}>
        <div style={{
          background: 'rgba(255,255,255,0.03)',
          border: '1px solid rgba(255,255,255,0.05)',
          borderRadius: 16,
          padding: 32,
        }}>
          
          {/* Étape 1 : Identification */}
          {currentStep === 1 && <Step1Identification form={form} handleChange={handleChange} />}
          
          {/* Étape 2 : Type d'hémopathie */}
          {currentStep === 2 && <Step2TypeHemopathie form={form} handleChange={handleChange} HEMOPATHIES={HEMOPATHIES} />}
          
          {/* Étape 3 : Examens biologiques (NFS) */}
          {currentStep === 3 && <Step3BiologieNFS form={form} handleNFSChange={handleNFSChange} selectedHemopathie={selectedHemopathie} />}
          
          {/* Étape 4 : Immunophénotypage */}
          {currentStep === 4 && <Step4Immunophenotypage form={form} handleChange={handleChange} toggleMarqueur={toggleMarqueur} MARQUEURS={MARQUEURS} />}
          
          {/* Étape 5 : Cytogénétique */}
          {currentStep === 5 && <Step5Cytogenetique form={form} handleChange={handleChange} MUTATIONS={MUTATIONS} selectedHemopathie={selectedHemopathie} />}
          
          {/* Étape 6 : Stade & Score */}
          {currentStep === 6 && <Step6StadeScore form={form} handleChange={handleChange} selectedHemopathie={selectedHemopathie} />}

        </div>

        {/* Navigation */}
        <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 24 }}>
          <button
            type="button"
            onClick={() => currentStep > 1 ? setCurrentStep(currentStep - 1) : navigate('/diagnostics')}
            style={{
              padding: '12px 24px',
              background: 'rgba(255,255,255,0.05)',
              border: '1px solid rgba(255,255,255,0.1)',
              borderRadius: 8,
              color: '#fff',
              fontSize: 14,
              cursor: 'pointer',
            }}
          >
            {currentStep === 1 ? 'Annuler' : '← Précédent'}
          </button>

          {currentStep < 6 ? (
            <button
              type="button"
              onClick={() => setCurrentStep(currentStep + 1)}
              style={{
                padding: '12px 32px',
                background: '#9b8afb',
                border: 'none',
                borderRadius: 8,
                color: '#fff',
                fontSize: 14,
                fontWeight: 700,
                cursor: 'pointer',
              }}
            >
              Suivant →
            </button>
          ) : (
            <button
              type="submit"
              disabled={loading}
              style={{
                padding: '12px 32px',
                background: loading ? '#6b7280' : '#00e5a0',
                border: 'none',
                borderRadius: 8,
                color: '#0a0f1e',
                fontSize: 14,
                fontWeight: 700,
                cursor: loading ? 'not-allowed' : 'pointer',
              }}
            >
              {loading ? 'Enregistrement...' : '✓ Enregistrer le diagnostic'}
            </button>
          )}
        </div>
      </form>
    </div>
  );
}

// ═══════════════════════════════════════════════════════════════════════════
// COMPOSANTS DES ÉTAPES
// ═══════════════════════════════════════════════════════════════════════════

function Step1Identification({ form, handleChange }) {
  return (
    <div>
      <StepTitle icon="📋" title="Identification du patient" subtitle="Informations générales sur le diagnostic" />
      
      <FormRow>
        <FormField label="Patient" required>
          <select className="form-input" value={form.patient} onChange={e => handleChange('patient', e.target.value)} required>
            <option value="">-- Sélectionner un patient --</option>
            <option value="1">Ahmed Ben Ali (P-2024-001)</option>
            <option value="2">Fatima Mansouri (P-2024-002)</option>
          </select>
        </FormField>

        <FormField label="Établissement" required>
          <input
            type="text"
            className="form-input"
            value={form.etablissement_diagnostic}
            onChange={e => handleChange('etablissement_diagnostic', e.target.value)}
            placeholder="Service d'Hématologie - CHU Tlemcen"
            required
          />
        </FormField>
      </FormRow>

      <FormRow>
        <FormField label="Date du diagnostic" required>
          <input
            type="date"
            className="form-input"
            value={form.date_diagnostic}
            onChange={e => handleChange('date_diagnostic', e.target.value)}
            required
          />
        </FormField>

        <FormField label="Date des premiers symptômes">
          <input
            type="date"
            className="form-input"
            value={form.date_premier_symptome}
            onChange={e => handleChange('date_premier_symptome', e.target.value)}
          />
        </FormField>
      </FormRow>

      <FormField label="Type de diagnostic">
        <select className="form-input" value={form.type_diagnostic} onChange={e => handleChange('type_diagnostic', e.target.value)}>
          <option value="initial">Initial</option>
          <option value="recidive">Récidive</option>
          <option value="progression">Progression</option>
        </select>
      </FormField>
    </div>
  );
}

function Step2TypeHemopathie({ form, handleChange, HEMOPATHIES }) {
  return (
    <div>
      <StepTitle icon="🩸" title="Type d'hémopathie maligne" subtitle="Sélectionnez le type précis de cancer hématologique" />
      
      {Object.entries(HEMOPATHIES).map(([category, items]) => (
        <div key={category} style={{ marginBottom: 32 }}>
          <h3 style={{ fontSize: 16, fontWeight: 700, color: '#9b8afb', marginBottom: 16, textTransform: 'uppercase' }}>
            {category.replace('_', ' ')}
          </h3>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: 12 }}>
            {items.map(item => (
              <div
                key={item.value}
                onClick={() => handleChange('type_hemopathie', item.value)}
                style={{
                  padding: '16px 20px',
                  background: form.type_hemopathie === item.value ? 'rgba(155,138,251,0.2)' : 'rgba(255,255,255,0.03)',
                  border: form.type_hemopathie === item.value ? '2px solid #9b8afb' : '1px solid rgba(255,255,255,0.05)',
                  borderRadius: 12,
                  cursor: 'pointer',
                  transition: 'all 0.2s',
                }}
                onMouseEnter={e => {
                  if (form.type_hemopathie !== item.value) {
                    e.currentTarget.style.background = 'rgba(255,255,255,0.05)';
                    e.currentTarget.style.borderColor = 'rgba(155,138,251,0.3)';
                  }
                }}
                onMouseLeave={e => {
                  if (form.type_hemopathie !== item.value) {
                    e.currentTarget.style.background = 'rgba(255,255,255,0.03)';
                    e.currentTarget.style.borderColor = 'rgba(255,255,255,0.05)';
                  }
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 8 }}>
                  <span style={{ fontSize: 24 }}>{item.icon}</span>
                  <div style={{ fontSize: 14, fontWeight: 700, flex: 1 }}>{item.label}</div>
                </div>
                <div style={{ fontSize: 11, color: '#9ca3af', marginLeft: 36 }}>
                  Examens clés : {item.examens.join(', ')}
                </div>
              </div>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}

function Step3BiologieNFS({ form, handleNFSChange, selectedHemopathie }) {
  return (
    <div>
      <StepTitle 
        icon="🔬" 
        title="Biologie hématologique" 
        subtitle={selectedHemopathie ? `Examens pour ${selectedHemopathie.label}` : 'NFS et frottis sanguin'}
      />
      
      <InfoBox type="info">
        <strong>Examens clés requis :</strong> {selectedHemopathie?.examens.join(', ') || 'NFS complète'}
      </InfoBox>

      <h3 style={{ fontSize: 16, fontWeight: 700, color: '#9b8afb', marginTop: 24, marginBottom: 16 }}>
        NFS (Numération Formule Sanguine)
      </h3>

      <FormRow>
        <FormField label="Hémoglobine (g/dL)">
          <input
            type="number"
            step="0.1"
            className="form-input"
            value={form.nfs.hemoglobine}
            onChange={e => handleNFSChange('hemoglobine', e.target.value)}
            placeholder="Ex: 12.5"
          />
        </FormField>

        <FormField label="Leucocytes (/mm³)">
          <input
            type="number"
            className="form-input"
            value={form.nfs.leucocytes}
            onChange={e => handleNFSChange('leucocytes', e.target.value)}
            placeholder="Ex: 8500"
          />
        </FormField>

        <FormField label="Plaquettes (/mm³)">
          <input
            type="number"
            className="form-input"
            value={form.nfs.plaquettes}
            onChange={e => handleNFSChange('plaquettes', e.target.value)}
            placeholder="Ex: 250000"
          />
        </FormField>
      </FormRow>

      <FormRow>
        <FormField label="Lymphocytes (/mm³)">
          <input
            type="number"
            className="form-input"
            value={form.nfs.lymphocytes}
            onChange={e => handleNFSChange('lymphocytes', e.target.value)}
            placeholder="Ex: 3000"
          />
        </FormField>

        <FormField label="Neutrophiles (/mm³)">
          <input
            type="number"
            className="form-input"
            value={form.nfs.neutrophiles}
            onChange={e => handleNFSChange('neutrophiles', e.target.value)}
            placeholder="Ex: 4500"
          />
        </FormField>

        <FormField label="Blastes sanguins (%)">
          <input
            type="number"
            step="0.1"
            className="form-input"
            value={form.nfs.blastes_sanguin}
            onChange={e => handleNFSChange('blastes_sanguin', e.target.value)}
            placeholder="Ex: 15.0"
          />
        </FormField>
      </FormRow>
    </div>
  );
}

function Step4Immunophenotypage({ form, handleChange, toggleMarqueur, MARQUEURS }) {
  return (
    <div>
      <StepTitle icon="🧬" title="Immunophénotypage" subtitle="Cytométrie en flux / Immunohistochimie" />
      
      <InfoBox type="info">
        Cliquez sur les marqueurs pour les classer comme <strong style={{color:'#00e5a0'}}>positifs</strong> ou <strong style={{color:'#ff4d6a'}}>négatifs</strong>
      </InfoBox>

      {Object.entries(MARQUEURS).map(([category, markers]) => (
        <div key={category} style={{ marginTop: 24 }}>
          <h3 style={{ fontSize: 14, fontWeight: 700, color: '#9ca3af', marginBottom: 12, textTransform: 'uppercase' }}>
            {category.replace('_', ' ')}
          </h3>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
            {markers.map(marker => {
              const isPositif = form.immunophenotypage.marqueurs_positifs.includes(marker);
              const isNegatif = form.immunophenotypage.marqueurs_negatifs.includes(marker);
              
              return (
                <div key={marker} style={{ display: 'flex', gap: 4 }}>
                  <button
                    type="button"
                    onClick={() => toggleMarqueur(marker, true)}
                    style={{
                      padding: '6px 12px',
                      background: isPositif ? '#00e5a0' : 'rgba(0,229,160,0.1)',
                      border: isPositif ? 'none' : '1px solid rgba(0,229,160,0.3)',
                      borderRadius: '6px 0 0 6px',
                      color: isPositif ? '#0a0f1e' : '#00e5a0',
                      fontSize: 12,
                      fontWeight: 700,
                      cursor: 'pointer',
                    }}
                  >
                    {marker} +
                  </button>
                  <button
                    type="button"
                    onClick={() => toggleMarqueur(marker, false)}
                    style={{
                      padding: '6px 12px',
                      background: isNegatif ? '#ff4d6a' : 'rgba(255,77,106,0.1)',
                      border: isNegatif ? 'none' : '1px solid rgba(255,77,106,0.3)',
                      borderRadius: '0 6px 6px 0',
                      color: isNegatif ? '#fff' : '#ff4d6a',
                      fontSize: 12,
                      fontWeight: 700,
                      cursor: 'pointer',
                    }}
                  >
                    -
                  </button>
                </div>
              );
            })}
          </div>
        </div>
      ))}

      <FormField label="Interprétation" style={{ marginTop: 32 }}>
        <textarea
          className="form-input"
          rows="3"
          value={form.immunophenotypage.interpretation}
          onChange={e => handleChange('immunophenotypage', { ...form.immunophenotypage, interpretation: e.target.value })}
          placeholder="Ex: Profil compatible avec LLC : CD19+, CD5+, CD23+, CD20 faible, SmIg faible"
        />
      </FormField>

      {form.immunophenotypage.marqueurs_positifs.length > 0 && (
        <div style={{ marginTop: 16, padding: 16, background: 'rgba(0,229,160,0.1)', borderRadius: 8, border: '1px solid rgba(0,229,160,0.2)' }}>
          <div style={{ fontSize: 13, fontWeight: 700, color: '#00e5a0', marginBottom: 8 }}>Marqueurs positifs ({form.immunophenotypage.marqueurs_positifs.length})</div>
          <div style={{ fontSize: 13, color: '#e5e7eb' }}>{form.immunophenotypage.marqueurs_positifs.join(', ')}</div>
        </div>
      )}
    </div>
  );
}

function Step5Cytogenetique({ form, handleChange, MUTATIONS, selectedHemopathie }) {
  return (
    <div>
      <StepTitle icon="🧪" title="Cytogénétique & Biologie moléculaire" subtitle="Anomalies chromosomiques et mutations" />
      
      <h3 style={{ fontSize: 16, fontWeight: 700, color: '#9b8afb', marginBottom: 16 }}>Mutations et anomalies génétiques</h3>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: 12 }}>
        {MUTATIONS.map(mutation => (
          <label
            key={mutation.name}
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: 12,
              padding: '12px 16px',
              background: form.cytogenetique[mutation.name] ? 'rgba(155,138,251,0.2)' : 'rgba(255,255,255,0.03)',
              border: form.cytogenetique[mutation.name] ? '1px solid #9b8afb' : '1px solid rgba(255,255,255,0.05)',
              borderRadius: 8,
              cursor: 'pointer',
              transition: 'all 0.2s',
            }}
          >
            <input
              type="checkbox"
              checked={form.cytogenetique[mutation.name]}
              onChange={e => handleChange('cytogenetique', { ...form.cytogenetique, [mutation.name]: e.target.checked })}
              style={{ width: 18, height: 18, cursor: 'pointer' }}
            />
            <div>
              <div style={{ fontSize: 13, fontWeight: 700 }}>{mutation.label}</div>
              <div style={{ fontSize: 11, color: '#9ca3af' }}>{mutation.pathologies.join(', ')}</div>
            </div>
          </label>
        ))}
      </div>
    </div>
  );
}

function Step6StadeScore({ form, handleChange, selectedHemopathie }) {
  const isLymphome = form.type_hemopathie?.includes('lymphome');
  
  return (
    <div>
      <StepTitle icon="📊" title="Stade & Score pronostique" subtitle="Classification et évaluation pronostique" />
      
      {isLymphome && (
        <>
          <h3 style={{ fontSize: 16, fontWeight: 700, color: '#9b8afb', marginBottom: 16 }}>Stade Ann Arbor</h3>
          <FormRow>
            <FormField label="Stade">
              <select className="form-input" value={form.stade_ann_arbor} onChange={e => handleChange('stade_ann_arbor', e.target.value)}>
                <option value="">-- Sélectionner --</option>
                <option value="I">Stade I</option>
                <option value="II">Stade II</option>
                <option value="III">Stade III</option>
                <option value="IV">Stade IV</option>
              </select>
            </FormField>

            <FormField label="Symptômes B">
              <select className="form-input" value={form.symptomes_b} onChange={e => handleChange('symptomes_b', e.target.value)}>
                <option value="">-- Sélectionner --</option>
                <option value="A">A (Absence)</option>
                <option value="B">B (Présents)</option>
              </select>
            </FormField>
          </FormRow>
        </>
      )}

      <h3 style={{ fontSize: 16, fontWeight: 700, color: '#9b8afb', marginTop: 24, marginBottom: 16 }}>Score pronostique</h3>
      <FormRow>
        <FormField label="Type de score">
          <select className="form-input" value={form.score_pronostique_type} onChange={e => handleChange('score_pronostique_type', e.target.value)}>
            <option value="">-- Sélectionner --</option>
            <option value="iss">ISS (Myélome)</option>
            <option value="binet">Binet (LLC)</option>
            <option value="rai">Rai (LLC)</option>
            <option value="ipss">IPSS (SMD)</option>
            <option value="dipss">DIPSS (Myélofibrose)</option>
            <option value="ipi">IPI (Lymphomes)</option>
          </select>
        </FormField>

        <FormField label="Valeur du score">
          <input
            type="text"
            className="form-input"
            value={form.score_pronostique_valeur}
            onChange={e => handleChange('score_pronostique_valeur', e.target.value)}
            placeholder="Ex: I, II, III, Faible, Élevé"
          />
        </FormField>
      </FormRow>

      <FormField label="Observations générales" style={{ marginTop: 24 }}>
        <textarea
          className="form-input"
          rows="4"
          value={form.observations}
          onChange={e => handleChange('observations', e.target.value)}
          placeholder="Notes complémentaires, particularités du diagnostic..."
        />
      </FormField>
    </div>
  );
}

// ═══════════════════════════════════════════════════════════════════════════
// COMPOSANTS UTILITAIRES
// ═══════════════════════════════════════════════════════════════════════════

function StepTitle({ icon, title, subtitle }) {
  return (
    <div style={{ marginBottom: 32 }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 8 }}>
        <span style={{ fontSize: 32 }}>{icon}</span>
        <h2 style={{ fontSize: 22, fontWeight: 800, margin: 0 }}>{title}</h2>
      </div>
      {subtitle && <p style={{ fontSize: 14, color: '#9ca3af', margin: '4px 0 0 44px' }}>{subtitle}</p>}
    </div>
  );
}

function FormRow({ children, style }) {
  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: 20, marginBottom: 20, ...style }}>
      {children}
    </div>
  );
}

function FormField({ label, required, children, style }) {
  return (
    <div style={{ ...style }}>
      <label style={{ display: 'block', fontSize: 13, fontWeight: 600, color: '#e5e7eb', marginBottom: 6 }}>
        {label} {required && <span style={{ color: '#ff4d6a' }}>*</span>}
      </label>
      {children}
    </div>
  );
}

function InfoBox({ type = 'info', children }) {
  const colors = {
    info: { bg: 'rgba(0,168,255,0.1)', border: 'rgba(0,168,255,0.3)', text: '#00a8ff' },
    success: { bg: 'rgba(0,229,160,0.1)', border: 'rgba(0,229,160,0.3)', text: '#00e5a0' },
    warning: { bg: 'rgba(245,166,35,0.1)', border: 'rgba(245,166,35,0.3)', text: '#f5a623' },
  };
  
  const color = colors[type];
  
  return (
    <div style={{
      padding: '12px 16px',
      background: color.bg,
      border: `1px solid ${color.border}`,
      borderRadius: 8,
      fontSize: 13,
      color: '#e5e7eb',
      marginBottom: 20,
    }}>
      {children}
    </div>
  );
}
