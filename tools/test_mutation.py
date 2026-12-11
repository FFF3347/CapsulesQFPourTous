# -*- coding: utf-8 -*-
"""Test de mutation du referentiel (A28) — s'execute ENTIQUEMENT dans une copie
isolee temporaire du depot. Ne modifie JAMAIS les valeurs reelles du depot.

Verifie que :
1. une valeur metier modifiee dans la copie -> apres regeneration (build.py),
   les simulateurs consomment bien la nouvelle valeur (resultat qui evolue) ;
2. la restauration de la valeur initiale -> resultats identiques au baseline ;
3. le depot reel est intact (hash avant/apres) et aucun residu dans la copie.
"""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

REF = 'src/data/qf-referentiel.json'
CAP22 = 'QF_capsule22_qualifier_evenement.html'
CAP12 = 'QF_capsule12_tenue_tension.html'
CAP06 = 'QF_capsule6_indemnisation.html'

def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()

NODE_STUB = r'''
const fs=require('fs');
const file=process.argv[1], fn=process.argv[2], setup=process.argv[3];
const s=fs.readFileSync(file,'utf8');
const script=s.match(/<script>([\s\S]*?)<\/script>/)[1];
let end=script.lastIndexOf(fn+'();');
if(end<0){ end=script.indexOf('init();go(0);'); }
const seg=script.substring(0, (end<0?script.length:end+fn.length+3));
const els={};
function mk(id){if(!els[id])els[id]={id,value:'',checked:false,textContent:'',innerHTML:'',style:{},classList:{add(){},remove(){},contains:()=>false},querySelector:()=>mk('sub'),querySelectorAll:()=>[],setAttribute(){},disabled:false};return els[id];}
global.document={getElementById:id=>mk(String(id).replace(/^#/,'')),querySelector:s=>mk(String(s).replace(/^#/,'')),querySelectorAll:()=>[],createElement:()=>mk('dyn')};
global.window=global; global.scrollTo=()=>{};
const qm=script.match(/\/\*QF_REF_BEGIN\*\/([\s\S]*?)\/\*QF_REF_END\*\//);
eval("var $=function(s){return document.querySelector(s)};"+(qm?qm[1]:"")+"\n"+setup+"\n"+seg);
const out=eval(fn+'('+ (fn==='simD' ? '' : '') +')');
console.log(mk(process.argv[4]).textContent);
'''

def simD_result(dirpath, ms):
    setup = ("document.getElementById('qU').value='5';document.getElementById('qDn').value='%d';" % ms)
    r = subprocess.run(['node', '-e', NODE_STUB, os.path.join(dirpath, CAP22), 'simD', setup, 'qOut'],
                       capture_output=True, text=True)
    return r.stdout.strip()

def ind_result(dirpath):
    setup = ("document.getElementById('ty').value='bt';document.getElementById('pw').value='12';" +
             "document.getElementById('hr').value='30';")
    r = subprocess.run(['node', '-e', NODE_STUB, os.path.join(dirpath, CAP06), 'ind', setup, 'tot'],
                       capture_output=True, text=True)
    return r.stdout.strip()

def simA_result(dirpath):
    setup = ("['sL','sS','sM','sI','sT','sU','sCos'].forEach(function(i,v){});" +
             "document.getElementById('sL').value='100';document.getElementById('sS').value='16';" +
             "document.getElementById('sM').value='0.0225';document.getElementById('sI').value='20';" +
             "document.getElementById('sT').value='mono';document.getElementById('sU').value='210';" +
             "document.getElementById('sCos').value='100';")
    # sT est un select : on force la valeur mono via value directe
    r = subprocess.run(['node', '-e', NODE_STUB, os.path.join(dirpath, CAP12), 'simA', setup, 'sOut'],
                       capture_output=True, text=True)
    return r.stdout.strip()

def build(dirpath):
    r = subprocess.run([sys.executable, 'tools/build.py'], cwd=dirpath, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr

def main():
    real_hashes = {f: sha(f) for f in [REF, CAP22, CAP12, CAP06]}
    tmp = tempfile.mkdtemp(prefix='qf_mutation_')
    try:
        for f in [REF, CAP22, CAP12, CAP06] + ['tools/build.py']:
            dst = os.path.join(tmp, f)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(ROOT, f), dst)

        # 1. baseline
        build(tmp)
        base_d = simD_result(tmp, 1500)      # 1,5 s -> CB attendu
        base_a = simA_result(tmp)
        base_i = ind_result(tmp)
        assert 'CB' in base_d, base_d
        assert '207' in base_a and 'sous la plage' in base_a, base_a
        assert '144' in base_i, base_i
        print('baseline OK: simD(1,5 s) ->', base_d[:60], '| simA contient 207 | ind(12 kVA,30 h) =', base_i)

        # 2. mutation isolee : cb_max_ms 180000 -> 1000  et bt_plage_min_v 207 -> 210
        refp = os.path.join(tmp, REF)
        d = json.load(open(refp, encoding='utf-8'))
        d['params']['cb_max_ms'] = 1000
        d['params']['bt_plage_min_v'] = 210
        d['params']['indem_eur_kva_le36'] = 3   # mutation bareme
        json.dump(d, open(refp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        build(tmp)
        mut_d = simD_result(tmp, 1500)       # 1,5 s > 1000 ms -> CL attendu
        mut_a = simA_result(tmp)
        mut_i = ind_result(tmp)    # 6 tranches x 36 EUR = 216 EUR attendu
        assert 'CL' in mut_d and 'CB' not in mut_d, mut_d
        assert '210' in mut_a and 'sous la plage' in mut_a, mut_a
        assert '216' in mut_i and '144' not in mut_i, mut_i
        print('mutation OK: simD(1,5 s) ->', mut_d[:60], '| simA seuil -> 210 | ind =', mut_i)

        # 3. restauration -> identique au baseline, aucun residu
        d['params']['cb_max_ms'] = 180000
        d['params']['bt_plage_min_v'] = 207
        d['params']['indem_eur_kva_le36'] = 2
        json.dump(d, open(refp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        build(tmp)
        assert simD_result(tmp, 1500) == base_d
        assert simA_result(tmp) == base_a
        assert ind_result(tmp) == base_i
        print('restauration OK: resultats identiques au baseline')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # 4. depot reel intact
    for f, h in real_hashes.items():
        assert sha(f) == h, 'depot reel modifie: %s' % f
    print('depot reel intact (hashs identiques), copie temporaire supprimee')
    print('TEST DE MUTATION OK')

if __name__ == '__main__':
    main()
