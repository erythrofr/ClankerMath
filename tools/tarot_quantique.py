#!/usr/bin/env python3
"""TAROT QUANTIQUE — générateur de charabia scientifique combinatoire.

Python 3.9+, bibliothèque standard uniquement. Les phrases sont des amorces
créatives, pas des énoncés scientifiques ni des hypothèses vérifiées.
"""
import argparse
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Nom:
    singulier: str
    pluriel: str
    genre: str

    def forme(self, pluriel=False):
        return self.pluriel if pluriel else self.singulier


# Dictionnaires éditables : (singulier, pluriel, genre grammatical).
DOMAINES = {
    "maths": [
        ("congruence", "congruences", "f"), ("auto-congruence", "auto-congruences", "f"),
        ("isomorphisme", "isomorphismes", "m"), ("endomorphisme", "endomorphismes", "m"),
        ("homologie", "homologies", "f"), ("cohomologie", "cohomologies", "f"),
        ("monodromie", "monodromies", "f"), ("holonomie", "holonomies", "f"),
        ("fibré", "fibrés", "m"), ("variété", "variétés", "f"),
        ("morphisme", "morphismes", "m"), ("involution", "involutions", "f"),
        ("convolution", "convolutions", "f"), ("dérivée", "dérivées", "f"),
        ("transformée", "transformées", "f"), ("spectre", "spectres", "m"),
        ("tenseur", "tenseurs", "m"), ("idéal", "idéaux", "m"),
        ("quotient", "quotients", "m"), ("résidu", "résidus", "m"),
        ("cocycle", "cocycles", "m"), ("lemme", "lemmes", "m"),
        ("invariant", "invariants", "m"), ("opérateur", "opérateurs", "m"),
        ("filtration", "filtrations", "f"), ("dualité", "dualités", "f"),
        ("mesure", "mesures", "f"), ("équivalence", "équivalences", "f"),
        ("obstruction", "obstructions", "f"), ("singularité", "singularités", "f"),
        ("bifurcation", "bifurcations", "f"), ("représentation", "représentations", "f"),
        ("décomposition", "décompositions", "f"), ("fonction zêta", "fonctions zêta", "f"),
        ("point fixe", "points fixes", "m"), ("noyau", "noyaux", "m"),
        ("flot", "flots", "m"), ("gradient", "gradients", "m"),
        ("symétrie", "symétries", "f"), ("partition", "partitions", "f"),
        ("catégorie", "catégories", "f"), ("foncteur", "foncteurs", "m"),
        ("attracteur", "attracteurs", "m"), ("faisceau", "faisceaux", "m"),
        ("réseau de Bravais", "réseaux de Bravais", "m"),
        ("somme de Gauss", "sommes de Gauss", "f"),
        ("transfert thêta", "transferts thêta", "m"),
        ("classe de conjugaison", "classes de conjugaison", "f"),
    ],
    "physique": [
        ("collision", "collisions", "f"), ("friction", "frictions", "f"),
        ("turbulence", "turbulences", "f"), ("résonance", "résonances", "f"),
        ("inertie", "inerties", "f"), ("impulsion", "impulsions", "f"),
        ("vorticité", "vorticités", "f"), ("cisaillement", "cisaillements", "m"),
        ("déplacement", "déplacements", "m"), ("mouvement", "mouvements", "m"),
        ("rotation", "rotations", "f"), ("précession", "précessions", "f"),
        ("oscillation", "oscillations", "f"), ("diffraction", "diffractions", "f"),
        ("interférence", "interférences", "f"), ("annihilation", "annihilations", "f"),
        ("dissipation", "dissipations", "f"), ("sillage", "sillages", "m"),
        ("viscosité", "viscosités", "f"), ("tension", "tensions", "f"),
        ("cavitation", "cavitations", "f"), ("effondrement", "effondrements", "m"),
        ("onde de choc", "ondes de choc", "f"), ("quasi-particule", "quasi-particules", "f"),
        ("décohérence", "décohérences", "f"), ("entropie", "entropies", "f"),
        ("polarisation", "polarisations", "f"), ("couplage", "couplages", "m"),
        ("compression", "compressions", "f"), ("tourbillon", "tourbillons", "m"),
    ],
    "geologie": [
        ("plaque tectonique", "plaques tectoniques", "f"), ("subduction", "subductions", "f"),
        ("faille", "failles", "f"), ("cristallisation", "cristallisations", "f"),
        ("sédimentation", "sédimentations", "f"), ("érosion", "érosions", "f"),
        ("strate", "strates", "f"), ("magma", "magmas", "m"),
        ("dérive continentale", "dérives continentales", "f"),
        ("fracture", "fractures", "f"), ("pli", "plis", "m"),
        ("inclusion", "inclusions", "f"), ("métamorphisme", "métamorphismes", "m"),
        ("frontière de grain", "frontières de grain", "f"),
        ("concrétion", "concrétions", "f"), ("discordance", "discordances", "f"),
        ("fragment", "fragments", "m"), ("dendrite", "dendrites", "f"),
    ],
    "vivant": [
        ("membrane", "membranes", "f"), ("morphogenèse", "morphogenèses", "f"),
        ("mutation", "mutations", "f"), ("synapse", "synapses", "f"),
        ("axone", "axones", "m"), ("mycélium", "mycéliums", "m"),
        ("symbiose", "symbioses", "f"), ("ramification", "ramifications", "f"),
        ("cicatrice", "cicatrices", "f"), ("organite", "organites", "m"),
        ("cornée", "cornées", "f"), ("pulsation", "pulsations", "f"),
        ("homéostasie", "homéostasies", "f"), ("apoptose", "apoptoses", "f"),
        ("sporulation", "sporulations", "f"), ("métabolisme", "métabolismes", "m"),
    ],
    "informatique": [
        ("aliasing", "aliasings", "m"), ("rétropropagation", "rétropropagations", "f"),
        ("quantification", "quantifications", "f"), ("hachage", "hachages", "m"),
        ("cache", "caches", "m"), ("latent", "latents", "m"),
        ("attention", "attentions", "f"), ("activation", "activations", "f"),
        ("distillation", "distillations", "f"), ("boucle", "boucles", "f"),
        ("bruit", "bruits", "m"), ("automate", "automates", "m"),
        ("parallaxe", "parallaxes", "f"), ("goulot d’étranglement", "goulots d’étranglement", "m"),
        ("échantillon", "échantillons", "m"), ("prédiction", "prédictions", "f"),
    ],
    "abstrait": [
        ("souvenir", "souvenirs", "m"), ("oubli", "oublis", "m"),
        ("discernabilité", "discernabilités", "f"), ("ambiguïté", "ambiguïtés", "f"),
        ("contradiction", "contradictions", "f"), ("consensus", "consensus", "m"),
        ("incertitude", "incertitudes", "f"), ("absence", "absences", "f"),
        ("nostalgie", "nostalgies", "f"), ("trace", "traces", "f"),
        ("écho", "échos", "m"), ("horizon", "horizons", "m"),
        ("ombre", "ombres", "f"), ("frontière", "frontières", "f"),
        ("rupture", "ruptures", "f"), ("vestige", "vestiges", "m"),
        ("intuition", "intuitions", "f"), ("paradoxe", "paradoxes", "m"),
    ],
    "wtf": [
        ("poulpe", "poulpes", "m"), ("chaussette", "chaussettes", "f"),
        ("locomotive", "locomotives", "f"), ("grumeau", "grumeaux", "m"),
        ("radiateur", "radiateurs", "m"), ("fromage", "fromages", "m"),
        ("trombone", "trombones", "m"), ("escargot", "escargots", "m"),
        ("piston", "pistons", "m"), ("biscotte", "biscottes", "f"),
        ("grenouille", "grenouilles", "f"), ("cornichon", "cornichons", "m"),
        ("passoire", "passoires", "f"), ("roulette", "roulettes", "f"),
    ],
}

# Masculin singulier, féminin singulier, masculin pluriel, féminin pluriel.
ADJECTIFS = [
    ("holotropique", "holotropique", "holotropiques", "holotropiques"),
    ("transversal", "transversale", "transversaux", "transversales"),
    ("anisotrope", "anisotrope", "anisotropes", "anisotropes"),
    ("rétrocausal", "rétrocausale", "rétrocausaux", "rétrocausales"),
    ("orthogonal", "orthogonale", "orthogonaux", "orthogonales"),
    ("cohomologique", "cohomologique", "cohomologiques", "cohomologiques"),
    ("non abélien", "non abélienne", "non abéliens", "non abéliennes"),
    ("p-adique", "p-adique", "p-adiques", "p-adiques"),
    ("galoisien", "galoisienne", "galoisiens", "galoisiennes"),
    ("spectral", "spectrale", "spectraux", "spectrales"),
    ("hyperbolique", "hyperbolique", "hyperboliques", "hyperboliques"),
    ("fractalaire", "fractalaire", "fractalaires", "fractalaires"),
    ("nilpotent", "nilpotente", "nilpotents", "nilpotentes"),
    ("ergodique", "ergodique", "ergodiques", "ergodiques"),
    ("asymptotique", "asymptotique", "asymptotiques", "asymptotiques"),
    ("stochastique", "stochastique", "stochastiques", "stochastiques"),
    ("dissipatif", "dissipative", "dissipatifs", "dissipatives"),
    ("évanescent", "évanescente", "évanescents", "évanescentes"),
    ("métastable", "métastable", "métastables", "métastables"),
    ("contre-intuitif", "contre-intuitive", "contre-intuitifs", "contre-intuitives"),
    ("involutif", "involutive", "involutifs", "involutives"),
    ("chiral", "chirale", "chiraux", "chirales"),
    ("pulsatoire", "pulsatoire", "pulsatoires", "pulsatoires"),
    ("hystérétique", "hystérétique", "hystérétiques", "hystérétiques"),
    ("topologique", "topologique", "topologiques", "topologiques"),
    ("viscoélastique", "viscoélastique", "viscoélastiques", "viscoélastiques"),
    ("auto-similaire", "auto-similaire", "auto-similaires", "auto-similaires"),
    ("unipolaire", "unipolaire", "unipolaires", "unipolaires"),
    ("homotopique", "homotopique", "homotopiques", "homotopiques"),
    ("mésoscopique", "mésoscopique", "mésoscopiques", "mésoscopiques"),
    ("contre-rotatif", "contre-rotative", "contre-rotatifs", "contre-rotatives"),
    ("non local", "non locale", "non locaux", "non locales"),
    ("projectif", "projective", "projectifs", "projectives"),
    ("tacite", "tacite", "tacites", "tacites"),
    ("auto-référentiel", "auto-référentielle", "auto-référentiels", "auto-référentielles"),
    ("quasi périodique", "quasi périodique", "quasi périodiques", "quasi périodiques"),
    ("oblique", "oblique", "obliques", "obliques"),
    ("récursif", "récursive", "récursifs", "récursives"),
    ("supersingulier", "supersingulière", "supersinguliers", "supersingulières"),
    ("infraliminaire", "infraliminaire", "infraliminaires", "infraliminaires"),
    ("fossile", "fossile", "fossiles", "fossiles"),
    ("impossible", "impossible", "impossibles", "impossibles"),
    ("palindromique", "palindromique", "palindromiques", "palindromiques"),
    ("inverse", "inverse", "inverses", "inverses"),
]

OPERATIONS = ["annihilation", "inversion", "projection", "compression", "torsion",
              "découplage", "repliement", "filtration", "migration", "renormalisation",
              "quantification", "réinjection", "permutation", "dilatation", "distillation",
              "effondrement", "auto-congruence", "conjugaison", "cristallisation"]
VERBES = ["engendre", "absorbe", "déforme", "renormalise", "contamine", "inverse",
          "érode", "cristallise", "mime", "court-circuite", "découple", "réinjecte"]


def elision(s):
    # Petit correctif : h aspirés connus et mots qui commencent par une voyelle.
    if s.lower().startswith(("hachage", "horizon")):
        return not s.lower().startswith("hachage")
    return s[0].lower() in "aàâäeéèêëiîïoôöuùûühyœ"


def de(s):
    return ("d’" if elision(s) else "de ") + s


def article(nom, s, pluriel=False):
    if pluriel:
        return "les " + s
    if elision(s):
        return "l’" + s
    return ("la " if nom.genre == "f" else "le ") + s


class Tarot:
    def __init__(self, seed=None, chaos=0.25):
        self.rng = random.Random(seed)
        self.chaos = chaos
        self.banques = {k: [Nom(*n) for n in v] for k, v in DOMAINES.items()}

    def tirage(self, domaine=None):
        r = self.rng
        # Une ancre mathématique, puis des domaines différents.
        ancre = r.choice(self.banques["maths"])
        candidats = [k for k in self.banques if k not in ("maths", "wtf")]
        if domaine and domaine != "maths":
            d1 = domaine
        else:
            d1 = r.choice(candidats)
        d2 = "wtf" if r.random() < self.chaos and d1 != "wtf" else r.choice([k for k in candidats if k != d1])
        b = r.choice(self.banques[d1])
        c = r.choice(self.banques[d2])
        # Adjectifs distincts, accordés en genre et en nombre.
        adj = iter(r.sample(ADJECTIFS, 3))

        def groupe(n, pluriel=False):
            index = 2 * int(pluriel) + int(n.genre == "f")
            return n.forme(pluriel) + " " + next(adj)[index]

        a1 = groupe(ancre)
        b1 = groupe(b)
        cp = groupe(c, True)
        a_art = article(ancre, a1)
        b_art = article(b, b1)
        op = r.choice(OPERATIONS)
        verbe = r.choice(VERBES)
        # Les modèles mélangent deux ou trois domaines, sans prétention de vérité.
        phrases = [
            f"{a1} {de('fragments')} {de(b1)}",
            f"{a1} {de(b1)}",
            f"{a1} {de('fragments')} {de(b1)} sous {op} {de(cp)}",
            f"{a1} {de(b1)} par {op} {de(cp)}",
            f"{op} {de(cp)} au seuil {de(a1)} et {de(b1)}",
            f"{a_art} {verbe} {b_art} par superposition {de(cp)}",
            f"{a1} — {b1} — {cp}",
            f"{a1} dans le sillage {de(b1)} à travers {cp}",
            f"{op} {de(b1)} : {a1} des {cp}",
            f"{a_art} {verbe} {b_art} sans conservation des {cp}",
            f"{a1} à la frontière entre {b1} et {cp}",
        ]
        s = r.choice(phrases)
        return s[0].upper() + s[1:]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("-n", "--nombre", type=int, default=7, help="nombre de cartes (défaut : 7)")
    p.add_argument("--seed", type=int, help="graine pour reproduire un tirage")
    p.add_argument("--chaos", type=float, default=0.25, help="probabilité d'injecter le domaine WTF, de 0 à 1")
    p.add_argument("--domaine", choices=DOMAINES, help="imposer un domaine secondaire (maths reste l'ancre)")
    args = p.parse_args()
    if args.nombre < 1:
        p.error("--nombre doit être positif")
    if not 0 <= args.chaos <= 1:
        p.error("--chaos doit être compris entre 0 et 1")
    tarot = Tarot(args.seed, args.chaos)
    for i in range(args.nombre):
        print(f"{i + 1:02d}. {tarot.tirage(args.domaine)}")


if __name__ == "__main__":
    main()
