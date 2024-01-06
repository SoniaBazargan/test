#!/usr/bin/env python
import subprocess

sac_script = '''
fg seismo
lh columns 2
evaluate 2*2
quit
'''

result = subprocess.run(['sac'], input=sac_script, text=True, capture_output=True)
print(result.stdout)


'''
'input' parameter takes the SAC script directly.
'text=True' allows using strings for input and output.
'capture_output=True' captures the command's output, which is then accessible through result.stdout.
'''
