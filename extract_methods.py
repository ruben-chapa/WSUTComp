import re
import os

if not os.path.exists('scratch'):
    os.makedirs('scratch')

with open('Classes/UTComp_ScoreBoardCTF.uc', 'r', encoding='utf-8') as f:
    text = f.read()

# Extract DrawPlayerInformation
match = re.search(r'simulated function DrawPlayerInformation.*?^\}', text, flags=re.DOTALL|re.MULTILINE)
if match:
    with open('scratch/DrawPlayerInformation.txt', 'w', encoding='utf-8') as f:
        f.write(match.group(0))
        
# Extract DrawPowerups
match = re.search(r'function DrawPowerups.*?^\}', text, flags=re.DOTALL|re.MULTILINE)
if match:
    with open('scratch/DrawPowerups.txt', 'w', encoding='utf-8') as f:
        f.write(match.group(0))

print("Extraction successful.")
