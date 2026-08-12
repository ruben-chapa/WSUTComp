import sys

def process_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    out_lines = []
    in_target_function = False
    
    target_functions = [
        'function DrawOtherPowerups(Canvas C)',
        'function DrawPowerups(Canvas C)',
        'function DrawOtherStats(Canvas C)',
        'function DrawStats(Canvas C)'
    ]
    
    for line in lines:
        stripped = line.strip()
        
        if any(tf in line for tf in target_functions):
            in_target_function = True
            
        if in_target_function:
            # If it's a code line that is not a local var, brace, or empty, inject here!
            if stripped and not stripped.startswith('local ') and not stripped.startswith('{') and not stripped.startswith('function') and not stripped.startswith('//'):
                out_lines.append('    if(class\'UTComp_ScoreBoard\'.default.bDrawLGIStats) { DrawLGIStats(C); return; }\n')
                in_target_function = False # injected
        
        out_lines.append(line)
        
    with open(filename, 'w', encoding='utf-8') as f:
        f.writelines(out_lines)

process_file('Classes/UTComp_ScoreBoardDM.uc')
process_file('Classes/UTComp_ScoreBoardTDM.uc')
