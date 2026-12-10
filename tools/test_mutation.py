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

def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()

NODE_STUB = r'''
const fs=require('fs');
const file=process.argv[1], fn=process.argv[2], setup=process.argv[3];
const s=fs.readFileSync(file,'utf8');
const script=s.match(/<script>([\s\S]*?)<\/script>/)[1];
const seg=script.substring(0, script.lastIndexOf(fn+'();')+fn.length+3);
const els={};
function mk(id){if(!els[id])els[id]={id,value:'',checked:false,textContent:'',innerHTML:'',style:{}};return els[id];}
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
    real_hashes = {f: sha(f) for f in [REF, CAP22, CAP12]}
    tmp = tempfile.mkdtemp(prefix='qf_mutation_')
    try:
        for f in [REF, CAP22, CAP12] + ['tools/build.py']:
            dst = os.path.join(tmp, f)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(ROOT, f), dst)

        # 1. baseline
        build(tmp)
        base_d = simD_result(tmp, 1500)      # 1,5 s -> CB attendu
        base_a = simA_result(tmp)
        assert 'CB' in base_d, base_d
        assert '207' in base_a and 'sous la plage' in base_a, base_a
        print('baseline OK: simD(1,5 s) ->', base_d[:60], '| simA contient 207')

        # 2. mutation isolee : cb_max_ms 180000 -> 1000  et bt_plage_min_v 207 -> 210
        refp = os.path.join(tmp, REF)
        d = json.load(open(refp, encoding='utf-8'))
        d['params']['cb_max_ms'] = 1000
        d['params']['bt_plage_min_v'] = 210
        json.dump(d, open(refp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        build(tmp)
        mut_d = simD_result(tmp, 1500)       # 1,5 s > 1000 ms -> CL attendu
        mut_a = simA_result(tmp)
        assert 'CL' in mut_d and 'CB' not in mut_d, mut_d
        assert '210' in mut_a and 'sous la plage' in mut_a, mut_a
        print('mutation OK: simD(1,5 s) ->', mut_d[:60], '| simA seuil -> 210')

        # 3. restauration -> identique au baseline, aucun residu
        d['params']['cb_max_ms'] = 180000
        d['params']['bt_plage_min_v'] = 207
        json.dump(d, open(refp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        build(tmp)
        assert simD_result(tmp, 1500) == base_d
        assert simA_result(tmp) == base_a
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
