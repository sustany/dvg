"""An illustration of attribution, independent of any sending service."""
from typing import NamedTuple

class Record(NamedTuple):
    actor: str
    action: str
    version: int
    destination: str

def approved(records, version, destination):
    return Record('person', 'approve sending', version, destination) in records

log = [Record('person','request draft',1,'A'),
       Record('software','save draft',2,'A'),
       Record('software','approve sending',2,'A')]
if approved(log,2,'A'):
    raise ValueError('Software activity was attributed to the person')
print('Drafting and saving give no evidence of human approval.')
log.append(Record('person','approve sending',2,'A'))
for version, office, expected in [(2,'A',True), (3,'A',False), (2,'B',False)]:
    found = approved(log, version, office)
    if found != expected:
        raise ValueError('Decision applied to the wrong record')
    print('Version',version,'for office',office,'→', 'approved' if found else 'unapproved')
