import sys;sys.path.insert(0,'/tmp')
from fix import *
# textos cortados (latim): (referência, rótulo) -> texto
TR={
('Haggai 1, 15b – 2, 9','1:15'):'In anno secundo Darii regis.',
('Acts 7, 55-60','7:60'):'Positis autem genibus, clamavit voce magna, dicens: Domine, ne statuas illis hoc peccatum. Et cum hoc dixisset, obdormivit in Domino.',
('Micah 5, 1-4a','5:4'):'Et erit iste pax.',
('Sirach 35, 12-14. 16-18','35:15'):'Dominus judex est, et non est apud illum gloria personæ.',
('Sirach 35, 12-14. 16-18','35:22'):'Et Dominus non elongabit: et judicabit justos, et faciet judicium.',
('Sirach 3, 2-6. 12-14','3:17'):'et in justitia ædificabitur tibi.',
('Hosea 11, 1-4. 8c-9','11:1'):'Quia puer Israël, et dilexi eum; et ex Ægypto vocavi filium meum.',
('Hosea 11, 1. 3-4. 8c-9','11:1'):'Quia puer Israël, et dilexi eum; et ex Ægypto vocavi filium meum.',
('Hosea 2, 16. 17b-18. 21-22','2:17'):'Et canet ibi juxta dies juventutis suæ, et juxta dies ascensionis suæ de terra Ægypti.',
('Hosea 2, 16. 17. 21-22','2:17'):'Et canet ibi juxta dies juventutis suæ, et juxta dies ascensionis suæ de terra Ægypti.',
}
SKIP={'Exodus 22, 20-26','Wisdom 6, 12-16','Sirach 15, 15-20','Sirach 26, 1-4. 13-16','Sirach 27, 30 – 28, 7','Isaiah 63, 16b-17. 19b; 64, 2b-7'}  # só em 2026
FX={k:v for k,v in F.items() if k not in SKIP}
def bkof(k): return re.match(r'^((?:\d )?[A-Za-z]+)',k)[1]
def latin(k,lab,vs): return [TR[k,lab]] if (k,lab) in TR else [t.replace('sacrificum','sacrificium') for t in lat(bkof(k),vs)]
