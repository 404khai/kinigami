"""Describe every generated result without depending on host paths or wall time."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
def main():
 names=sorted('allstock bindings bridge clear enclose frontier gages key local narrow neighbor package phase-pairs register resolve servicecontrol servicepath sphere train verdict yaw'.split())
 results={n+'98.json':digest(D/(n+'98.json')) for n in names}
 p=D.parent/'keyed-saddle94'/'SHA256SUMS'
 data=dict(label='exploratory',scope='Counterexamples and conditional signed gearing screen; no installed power-off or service closure.',base='5faafd56b0176612f2e0dc335721aa0ad7729531',frozen_take94_checksum_list_sha256=digest(p),frozen_take94_files=len(p.read_text().splitlines()),result_sha256=results,result_count=len(results),compare='check-clean98.sh compares the data results and this manifest in an empty output directory')
 (D/'manifest98.json').write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()
