"""Observed Blackboard file inventory, 29 Dec 2026. No credentials are stored."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://bb.cuhk.edu.cn/bbcswebdav/'
records = []
def item(name, category, pid, rid, local=None):
    records.append(dict(id=f'{pid}-{rid}', name=name, category=category,
        url=f'{BASE}pid-{pid}-dt-content-rid-{rid}_1/xid-{rid}_1',
        path=local, status='local' if local and (ROOT/local).exists() else 'link-only'))

lectures=[(657640,12450265),(662072,12450264),(662073,12472264),(666117,12472263),
 (668491,12503456),(668989,12510679),(670368,12582579),(671954,12582577),
 (674261,12794685),(677148,12772628),(680889,12922279),(682218,12969815),
 (682225,12969841),(682227,12969847),(682228,12969878),(682229,12969886)]
for i,(pid,rid) in enumerate(lectures,1):
    item(f'Chapter {i:02}.pdf','lectures',pid,rid,f'materials/lectures/Chapter-{i:02}.pdf')
homework=[(660279,12443606,12510602),(665087,12465740,12617847),
 (668969,12510495,12699529),(672707,12617846,12783200),(674985,12699528,12905240),
 (677553,12783308,13281557),(677691,12788041,13281558),(677696,12788074,13281565),
 (677698,12788087,13281604),(677704,12788203,13339238),(677705,12788212,13432824),
 (677708,12788236,13532474)]
for i,(pid,rid,sol) in enumerate(homework,1):
    item(f'HW {i:02}.pdf','homework',pid,rid,f'materials/homework/HW-{i:02}.pdf')
    item(f'HW {i:02} Solution.pdf','solutions',pid,sol,f'materials/homework/HW-{i:02}-Solution.pdf')
exam=[('PHY1001_midterm_2025.pdf',675459,12711664),
 ('PHY1001_Midterm_2510.pdf',675459,12711665),
 ('PHY1001_Midterm_2520_solutions and grading guideline.pdf',675459,12711666),
 ('PHY1001_Midterm_2520.pdf',675459,12711667),
 ('2025_PHY1001_midterm_Solution Guide.pdf',675459,12768940),
 ('PHY1001_Midterm_2510_Solution_final.pdf',675459,12768947),
 ('PHY1001_Final_2520_Solution and grading guideline..pdf',675461,12711674),
 ('PHY1001_Final_2520.pdf',675461,12711675),
 ('PHY1001_Final_2025_Solutions_Guidelines.pdf',675461,12711720),
 ('PHY1001_Final_2025.pdf',675461,12711726),
 ('PHY1001_Midterm_2610-V02.pdf',687456,13164524),
 ('2610PHY1001 Midterm Exam A_Solution.pdf',687456,13164525),
 ('2610PHY1001 Midterm Exam B_Solution.pdf',687456,13165298)]
for name,pid,rid in exam:item(name,'exams',pid,rid,'materials/exams/'+name)
item('Introduction','information',657642,12439280,'materials/Introduction.pdf')
item('TA Intro_PHY1001 Mechanics.pptx','information',657449,12438868)
item('TA(USTF)Responsibilities_26_PHY1001.xlsx','information',657449,12475439)
item('The Crash at Crush | A Short Documentary | Fascinating Horror.mp4','videos',668491,12534805)
item('gyroscope-precession-bilingual.mp4','videos',680889,12980154)
video_groups=[(677698,13281605,'HW09',[
 'Gravity in three dimensions','Escape speeds','Jumping off an asteroid',
 'Reconciling two potential energies','Your weight on Everest','On the planet Mongo',
 'A binary star with equal masses','A black hole the size of a proton',
 'Using Keplers third law','A rod and a sphere','Three stars in a triangle',
 'A flight plan to Mars','A comet at perihelion and aphelion']),
 (677704,13339226,'HW10',['A block between two springs','Two springs in a line',
 'A pendulum with a spring','A pendulum made of a disk on a rod',
 'A square of sticks hung by a corner','A disk on a twisting fiber',
 'A pendulum at a large amplitude','Reduced mass and the HCl molecule',
 'Damped oscillation','A driven damped oscillator']),
 (677705,13432825,'HW11',['Reading a wave function','Checking the wave equation',
 'Adding two waves','Wave speed and particle speed','A wave on three strings',
 'The power of a wave on a wire','Standing waves on a string with a weight',
 'A wave that dissipates','A standing wave','Waves of arbitrary shape']),
 (677708,13532475,'HW12',['The speed of sound in a liquid and a metal',
 'Standing sound waves in a pipe','Two loudspeakers on a line','The faintest sound',
 'The wavelength of a moving siren','A song on Dune','Moving source and moving listener',
 'Beats from two train whistles','Sonar between two submarines','The sonic boom of a jet'])]
for pid,first,prefix,names in video_groups:
    for i,name in enumerate(names):
        rid=first+i
        if prefix=='HW10' and i>=6:rid+=2
        if prefix=='HW11' and i>=7:rid+=3
        if prefix=='HW11' and i>=8:rid+=2
        item(f'{prefix}_P{i+1:02}_'+name.replace(' ','_')+'.mp4','videos',pid,rid)

def write():
    (ROOT/'source/materials.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
if __name__=='__main__':write()
