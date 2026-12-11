import React, { useMemo, useState } from 'react';
import { CAPSULES } from './capsules.js';

const FAMILLES = ['fond', 'exploit', 'regl', 'trans', 'relcli', 'secu'];
const FAM_LABEL = { fond: 'Fondamentaux électriques', exploit: 'Exploitation du réseau', regl: 'Réglementation et responsabilité', trans: 'Transition énergétique', relcli: 'Relation client et diagnostic', secu: 'Sécurité et validation des acquis' };
const MODES = [
  { id: 'all', label: 'Tout voir' },
  { id: 'dec', label: 'Découverte (1–8)' },
  { id: 'app', label: 'Approfondissement (9–24)' },
  { id: 'num', label: 'Parcours numéroté (1→24)' },
];
const SYNO = { cma: 'client mal alimenté', malten: 'défaut terre', linky: 'compteur communicant données', turpe: 'tarif indemnisation', irve: 'véhicule électrique recharge', elagage: 'élagage végétation' };

function normalize(s) {
  return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
}

export default function App() {
  const [mode, setMode] = useState('dec'); // défaut : Découverte, comme le portail vanilla
  const [query, setQuery] = useState('');

  const visible = useMemo(() => {
    const q = normalize(query.trim());
    const words = q ? q.split(/\s+/).map(w => SYNO[w] ? w + ' ' + SYNO[w] : w) : [];
    return CAPSULES
      .filter(c => mode === 'all' || mode === 'num' || c.mode === mode)
      .map(c => {
        let score = 0;
        const hay = normalize((c.titre + ' ' + c.desc + ' ' + c.k + ' ' + c.duree));
        for (const w of words) {
          const [k, ...rest] = w.split(' ');
          if (hay.includes(k)) score += rest.length ? 3 : 2;
          else if (hay.includes(w)) score += 1;
        }
        return { ...c, score };
      })
      .filter(c => !words.length || c.score > 0)
      .sort((a, b) => (words.length ? b.score - a.score || a.num - b.num : (mode === 'all' ? 0 : a.num - b.num)));
  }, [mode, query]);

  const parFamille = useMemo(() => {
    if (mode !== 'all') return null;
    const g = {};
    for (const c of visible) (g[c.famille] = g[c.famille] || []).push(c);
    return g;
  }, [visible, mode]);

  return (
    <main>
      <header className="top">
        <h1>La QF pour tous <span className="poc">POC React — V2.2</span></h1>
        <p className="lead">24 capsules pour comprendre la qualité de fourniture. Variante React du portail, build statique 100 % hors ligne.</p>
      </header>

      <div className="modes" role="tablist" aria-label="Modes de navigation">
        {MODES.map(m => (
          <button key={m.id} role="tab" aria-selected={mode === m.id}
            className={'btn' + (mode === m.id ? ' main on' : '')}
            onClick={() => setMode(m.id)}>{m.label}</button>
        ))}
      </div>

      <label htmlFor="search">Rechercher une capsule, une notion, un acronyme (hors ligne) :</label>
      <input id="search" type="search" value={query} onChange={e => setQuery(e.target.value)}
        placeholder="Ex. : CMA, creux de tension, TURPE, Linky, indemnisation…" autoComplete="off" />
      {query && visible.length === 0 && <p id="noRes">Aucune capsule ne correspond.</p>}

      <div id="list">
        {mode === 'all' && parFamille
          ? FAMILLES.filter(f => parFamille[f]).map(f => (
              <section key={f}>
                <h2 className="fam">{FAM_LABEL[f]}</h2>
                <div className="grid">
                  {parFamille[f].map(c => <Carte key={c.num} c={c} />)}
                </div>
              </section>
            ))
          : <div className="grid">{visible.map(c => <Carte key={c.num} c={c} />)}</div>}
      </div>

      <p className="note">Outils : <a href="../bilan-avance.html">Bilan avancé</a> · <a href="../diagnostic.html">Diagnostic QF</a> · <a href="../index.html">Portail vanilla (référence)</a></p>
    </main>
  );
}

function Carte({ c }) {
  return (
    <a className="cap" href={'../' + c.href}>
      <span className="num">{c.num}</span>
      <span><b className="ct">{c.titre}</b><p>{c.desc}</p><small>{c.duree}</small></span>
    </a>
  );
}
