export type Level = 'min' | 'central' | 'max'
export type Range = Record<Level, number>
export type Budget = { depenses: Range; recettes: Range; solde_net: Range }
export type Impact = Record<`depenses_${Level}` | `recettes_${Level}` | 'solde_net_central', number> & {
  type_depense: string; niveau_confiance: string; horizon_effet: string
}
export type Option = { id: string; name: string; axis: string; budget: Impact; macro: Record<string, string> }
export type Verdict = 'SOLID' | 'A_RENFORCER' | 'A_REFAIRE'
export type Coverage = { total: number; controles: number; accessibles: number; taux: number | null; statuts: Partial<Record<string, number>> }
export type Theme = {
  id: string; title: string; pole: string; options: Option[]
  audit: {
    moyenne: number; verdict: Verdict; mots: number; http: Coverage; sources_uniques: number
    notes: Record<string, boolean>; confiance: Record<string, { nombre: number; part: number }>
  }
}
export type Selection = Record<string, string>
export type Kind = 'conflit' | 'tension' | 'synergie'
export type Edge = {
  left: string; right: string; kind: Kind; a: string; b: string; detail: string; origin: string; resource: string
}
export type Correction = {
  id: string; motif: string; justification: string; variantes_requises: string[]
  delta_depenses: Range; delta_recettes: Range
}
type Allocation = Record<'fonctionnement' | 'investissement_productif' | 'transfert', number>
export type Relations = {
  edges: Edge[]; required: Edge[]; corrections: Correction[]
  allocations?: { variants: Record<string, Allocation>; corrections: Record<string, Allocation> }
}
export type Preset = {
  id: string; name: string; selection: Selection; gates: number; budget: Budget; expectedAlerts: Record<Kind, number>
}
export type Catalog = {
  themes: Theme[]; poles: string[]; programs: Preset[]; draft: boolean; ready: boolean; date: string; http: Coverage
  httpGlobal?: Coverage | null
}
export type Source = { source: string; url?: string }
export type Variant = {
  id: string; nom: string; axe_strategique: string; vision_directrice: string
  mecanismes_concrets: { nom: string; description: string; instrument: string }[]
  impact_budgetaire_annuel_mdeur: Impact & { hypothese_chiffrage: string }
  arbitrages_et_perdants: string[]
  benchmarks_references: (Source & {
    pays: string; politique: string; resultat_observe: string; condition_transposition_france: string
  })[]
}
export type Topic = {
  diagnostic: {
    constat_synthetique: string
    chiffres_cles: (Source & { indicateur: string; valeur: string; annee: string })[]
    idees_recues_debunkees: (Source & { idee_recue: string; realite_empirique: string })[]
  }
  variants: Variant[]; dossier: string; critique: string
  axes: Record<string, { note: number; justification: string }>
  defects: string[]; sources: Record<string, { statut: string; http?: number }>
}
export type Scenario = {
  id: string; nom: string; vision: string; financement: string; passage_sec_tresorerie: string; talon_achille: string
  calendrier: { an: number; mesures: string; dette_pib_pct: number; dette_cible_h_pct?: number }[]
  choix: { theme_id: string; variante_id: string; ajustement: string }[]
  conditions_suspensives: Gate[]
  budget: Budget; corrections_appliquees: string[]
  simulation?: Simulation
}
export type Gate = {
  id: string; variante: string; variante_cible: string; condition: string; avant_execution: string; si_echec: string
  criticite?: 'critique_an1' | 'structurelle_an2_3' | 'accompagnement'
  intitule?: string; motif_priorite?: string
}
export type Shock = 'central' | 'plus50' | 'plus100'
export type MacroYear = {
  annee: number; dette_pib_pct: number; deficit_pib_pct: number; solde_pib_pct: number
  pib_reel: number; pib_nominal: number; recettes: number; depenses: number
  solde_primaire: number; interets: number; solde: number; dette: number
  besoin_sectoriel: number; financement: number; marge_directe: number; retour_po: number
}
export type MacroMetric = 'dette_pib_pct' | 'deficit_pib_pct'
export type ResourceLine = {
  cle: string; nom: string; nature: 'recette' | 'perte' | 'economie'
  calcul: string; justification: string; condition: string; sources: string[]
  statique: number[]; net: number[]; min: number[]; max: number[]
}
export type Simulation = {
  code: string; arbitrage: string; chemins: Record<Shock, MacroYear[]>; ressources: ResourceLine[]
  controles_p2?: { net?: { annee: number; cfe: number; baisse_electrique: number; parcours: number; manque: number;
    admissions: { relais_haut: { places: number } } }[] }
}
export type MacroSource = { institution: string; annee: string; url: string }
export type Comparison = { programs: Scenario[]; oat: string; coherence: string; hasBook: boolean; hasRegister: boolean
  review: { titre: string; preuve: string; limite: string }[]
  reviewVerdict?: Verdict | null; httpGlobal?: Coverage | null; httpSynthesis?: Coverage | null; sources?: MacroSource[]
  schedules?: Record<string, { activite_points: number[]; tva_points: number[]; sous_indexation_points: number[] }>
}
